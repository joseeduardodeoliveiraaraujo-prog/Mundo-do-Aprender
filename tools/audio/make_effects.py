"""Efeitos sonoros do jogo (assets/sounds/effects/<nome>.wav), sintetizados aqui.

Sons curtos e suaves, pensados para crianças com sensibilidade auditiva (AGENTS.md):
- sem início abrupto (ataque de 6 ms ou mais) e com final que some devagar;
- notas médias (nada agudo ou estridente), timbre de sino/madeira, sem ruído forte;
- curtos (0,1 a 1 s), com pico de -9 dBFS (o clique e o sopro, mais baixos);
- nada de som de erro: as respostas que não servem não têm efeito.

São nossos, sem licença de terceiros. WAV mono 22 050 Hz, 16 bits (todos os navegadores tocam).

Uso, na pasta do projeto:  python tools/audio/make_effects.py
"""
import wave
from pathlib import Path

import numpy as np

RATE = 22050
PEAK_DB = -9.0
OUT = Path(__file__).resolve().parents[2] / 'assets' / 'sounds' / 'effects'

# Notas (Hz): escala pentatônica de dó, região média.
C5, D5, E5, G5, A5, C6, E6, G6 = 523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1318.5, 1568.0


def timeline(seconds):
    return np.arange(int(RATE * seconds)) / RATE


def envelope(t, attack, decay):
    """Sobe em `attack` segundos (curva suave) e cai exponencialmente (`decay` = constante de tempo)."""
    rise = np.clip(t / attack, 0, 1)
    rise = 0.5 - 0.5 * np.cos(np.pi * rise)
    return rise * np.exp(-np.maximum(t - attack, 0) / decay)


def fade_out(signal, seconds=0.03):
    n = min(len(signal), int(RATE * seconds))
    signal[-n:] *= np.linspace(1, 0, n)
    return signal


def tone(freq, seconds, attack=0.006, decay=0.12, glide_to=None, partials=((1, 1.0), (2, 0.18), (3, 0.05))):
    """Nota de timbre macio (poucos harmônicos); `glide_to` desliza a altura até outra frequência."""
    t = timeline(seconds)
    freqs = np.full_like(t, freq) if glide_to is None else freq * (glide_to / freq) ** (t / seconds)
    phase = 2 * np.pi * np.cumsum(freqs) / RATE
    wave_ = sum(amp * np.sin(mult * phase) for mult, amp in partials)
    return fade_out(wave_ * envelope(t, attack, decay))


def bell(freq, seconds, decay=0.25):
    """Sininho: fundamental com parciais de sino bem fracos."""
    return tone(freq, seconds, attack=0.008, decay=decay, partials=((1, 1.0), (2.0, 0.12), (2.76, 0.06), (5.4, 0.015)))


def soft_noise(seconds, attack, decay, smooth=0.985):
    """Sopro: ruído passado por um filtro passa-baixa simples (sem chiado agudo)."""
    rng = np.random.default_rng(7)
    raw = rng.uniform(-1, 1, int(RATE * seconds))
    out = np.empty_like(raw)
    acc = 0.0
    for i, value in enumerate(raw):
        acc = smooth * acc + (1 - smooth) * value
        out[i] = acc
    out /= np.max(np.abs(out))
    return fade_out(out * envelope(timeline(seconds), attack, decay))


def mix(*parts):
    """Junta trechos que começam em tempos diferentes: (início em segundos, sinal)."""
    length = max(int(start * RATE) + len(sig) for start, sig in parts)
    out = np.zeros(length)
    for start, sig in parts:
        i = int(start * RATE)
        out[i:i + len(sig)] += sig
    return out


EFFECTS = {
    # Escolher uma resposta ou um cartão: um toque curto de madeira.
    'select': lambda: tone(G5, 0.12, attack=0.006, decay=0.035),
    # Pegar um objeto: sobe um pouquinho.
    'pick': lambda: tone(D5, 0.16, attack=0.008, decay=0.05, glide_to=A5),
    # Pôr no lugar / passo feito: desce e assenta.
    'place': lambda: tone(A5, 0.2, attack=0.008, decay=0.06, glide_to=E5),
    # Achar o que procurava (lupa, animal, lugar): duas notas subindo.
    'found': lambda: mix((0, bell(E5, 0.3, decay=0.08)), (0.09, bell(A5, 0.4, decay=0.12))),
    # Estrela ganha: três notas de sininho, calmas.
    'star': lambda: mix((0, bell(C6, 0.5, decay=0.12)), (0.13, bell(E6, 0.5, decay=0.12)), (0.26, bell(G6, 0.9, decay=0.25))),
    # Caminho aberto (quebra-cabeça resolvido): um "clique" macio e duas notas.
    'unlock': lambda: mix((0, tone(G5, 0.06, attack=0.006, decay=0.015) * 0.6), (0.1, bell(C5, 0.5, decay=0.15)), (0.22, bell(G5, 0.7, decay=0.2))),
    # Entrar ou sair de um lugar: um sopro curto e baixo.
    'door': lambda: soft_noise(0.4, attack=0.12, decay=0.12),
}

# Alguns ficam mais baixos que a referência (dB a menos).
QUIETER = {'select': 3, 'door': 6}


def save(name, signal):
    peak = np.max(np.abs(signal))
    signal = signal / peak * 10 ** ((PEAK_DB - QUIETER.get(name, 0)) / 20) if peak > 0 else signal
    data = (np.clip(signal, -1, 1) * 32767).astype('<i2')
    with wave.open(str(OUT / f'{name}.wav'), 'wb') as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(RATE)
        file.writeframes(data.tobytes())


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, make in EFFECTS.items():
        save(name, make())
    print(f'{len(EFFECTS)} efeitos em {OUT}')


if __name__ == '__main__':
    main()
