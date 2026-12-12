"""Prepara os sons gravados dos animais: assets/sounds/animals/<animal>.wav.

Recebe uma pasta com as gravações originais em WAV (PCM 16 ou 24 bits), cada uma com o nome
do animal (cow.wav, dog.wav, cat.wav, horse.wav, chicken.wav, duck.wav, lion.wav, elephant.wav,
monkey.wav). Para cada uma, seguindo assets/sounds/animals/README.md:
- junta os canais (mono) e passa para 22 050 Hz (arquivo leve);
- escolhe o trecho mais forte de até 2,2 s (até ~100 KB) (ou o trecho dado em CUTS) e corta ali;
- suaviza o começo e o fim (sem início abrupto);
- ajusta o volume pela média (referência parecida com -16 LUFS), com pico máximo de -3 dBFS.

Depois de rodar, ligue o arquivo em js/data/animals/catalog.js (`file`) e registre a origem
e a licença em assets/sounds/animals/CREDITS.md. Ouça sempre o resultado antes de usar.

Uso, na pasta do projeto:  python tools/audio/prepare_animals.py <pasta-com-originais>
"""
import sys
import wave
from pathlib import Path

import numpy as np

RATE = 22050
MAX_SECONDS = 2.2
FADE_IN, FADE_OUT = 0.03, 0.25
TARGET_RMS_DB = -20.0  # média do trecho (aproxima -16 LUFS para sons de animais)
PEAK_DB = -3.0
ANIMALS = ['cow', 'dog', 'cat', 'horse', 'chicken', 'duck', 'lion', 'elephant', 'monkey']
OUT = Path(__file__).resolve().parents[2] / 'assets' / 'sounds' / 'animals'

# Trecho escolhido à mão (início e duração em segundos), quando o automático não ficar bom.
CUTS = {
    'cow': (11.2, 1.9),   # o último mugido, inteiro
    'cat': (3.3, 1.2),    # um miado inteiro (o segundo da gravação)
    'horse': (2.7, 2.1),  # um relincho inteiro (o segundo da gravação)
    'lion': (5.4, 2.0),   # um rugido mais brando (o mais forte, perto de 10 s, é intenso demais)
}


def read(path):
    with wave.open(str(path), 'rb') as file:
        channels, width, rate = file.getnchannels(), file.getsampwidth(), file.getframerate()
        raw = file.readframes(file.getnframes())
    if width == 2:
        data = np.frombuffer(raw, '<i2').astype(np.float64) / 32768
    elif width == 3:
        bytes_ = np.frombuffer(raw, np.uint8).reshape(-1, 3)
        ints = (bytes_[:, 0].astype(np.int32) | (bytes_[:, 1].astype(np.int32) << 8) | (bytes_[:, 2].astype(np.int32) << 16))
        ints = np.where(ints & 0x800000, ints - 0x1000000, ints)
        data = ints.astype(np.float64) / 8388608
    else:
        raise ValueError(f'{path.name}: só WAV de 16 ou 24 bits')
    return data.reshape(-1, channels).mean(axis=1), rate


def resample(signal, rate):
    if rate == RATE:
        return signal
    # Média por blocos antes de reduzir a taxa (evita chiado), depois interpolação.
    factor = max(1, int(rate // RATE))
    if factor > 1:
        signal = np.convolve(signal, np.ones(factor) / factor, mode='same')
    times = np.arange(int(len(signal) * RATE / rate)) * rate / RATE
    return np.interp(times, np.arange(len(signal)), signal)


def loudest(signal, seconds):
    """Início do trecho de `seconds` com mais energia."""
    size = int(seconds * RATE)
    if len(signal) <= size:
        return 0
    energy = np.convolve(signal ** 2, np.ones(size), mode='valid')
    return int(np.argmax(energy))


def prepare(path, name):
    signal, rate = read(path)
    signal = resample(signal, rate)
    start, length = CUTS.get(name, (None, MAX_SECONDS))
    begin = int(start * RATE) if start is not None else loudest(signal, length)
    piece = signal[begin:begin + int(length * RATE)].copy()
    piece -= piece.mean()
    fade_in, fade_out = int(FADE_IN * RATE), int(min(FADE_OUT, len(piece) / RATE / 4) * RATE)
    piece[:fade_in] *= np.linspace(0, 1, fade_in)
    piece[-fade_out:] *= np.linspace(1, 0, fade_out)
    rms = np.sqrt(np.mean(piece ** 2)) or 1
    piece *= 10 ** (TARGET_RMS_DB / 20) / rms
    peak = np.max(np.abs(piece))
    limit = 10 ** (PEAK_DB / 20)
    if peak > limit:
        piece *= limit / peak
    with wave.open(str(OUT / f'{name}.wav'), 'wb') as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(RATE)
        file.writeframes((np.clip(piece, -1, 1) * 32767).astype('<i2').tobytes())
    return len(piece) / RATE, begin / RATE


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    source = Path(sys.argv[1])
    for name in ANIMALS:
        path = source / f'{name}.wav'
        if not path.exists():
            print(f'  {name}: sem gravação (continua a imitação pela voz)')
            continue
        seconds, begin = prepare(path, name)
        print(f'  {name}: {seconds:.1f} s, a partir de {begin:.1f} s do original')


if __name__ == '__main__':
    main()
