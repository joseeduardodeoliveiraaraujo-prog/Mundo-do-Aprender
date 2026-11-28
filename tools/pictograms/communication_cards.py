"""
Pictogramas dos cartões de comunicação (assets/images/communication/cards/<nome>.svg).

Mesmo estilo dos cartões da rotina (pictokit.py): o Noa fazendo o gesto ou
mostrando o objeto, cores da paleta, borda fina em tom escuro, sem texto.
Fundo lilás (comunicação); "parar" usa fundo coral claro.

Uso: python tools/pictograms/communication_cards.py   (reescreve os SVGs)
"""

from pathlib import Path

from pictokit import *  # noqa: F401,F403

OUT = Path(__file__).resolve().parents[2] / 'assets' / 'images' / 'communication' / 'cards'
LILAC = '#efe8fa'
PEACH = '#f6e3dc'
JAM, JAM_D = '#d0605a', '#8f3a36'


def card(*parts, bg=LILAC):
    return svg(*parts, bg=bg)


def arm(x1, y1, x2, y2):
    """Braço do Noa (manga + pele) de (x1, y1) até a mão em (x2, y2)."""
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{SKIN}" stroke-width="5" stroke-linecap="round"/>'


CARDS = {
    # Quero água: Noa segurando um copo de água.
    'water': card(
        body(28, 52, 22, 20),
        head(28, 38, 11),
        arm(36, 58, 46, 52),
        f'<path d="M44 30h20l-3 30q0 3 -3 3h-8q-3 0 -3 -3z" fill="#f4fbfd" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M45.6 40h16.8l-1.9 19q0 2 -2 2h-9q-2 0 -2 -2z" fill="{WATER}"/>',
        f'<path d="M49 34v20" stroke="{WHITE}" stroke-width="2" stroke-linecap="round" opacity="0.9"/>',
        f'<circle cx="46" cy="52" r="3.5" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>',
        f'<path d="M58 12q-5 7 -5 10a5 5 0 0 0 10 0q0 -3 -5 -10z" fill="{WATER}" stroke="{SHIRT_D}" stroke-width="1.5"/>',
    ),
    # Apontar: mão com o dedo indicador mostrando algo.
    'point': card(
        pointing_hand(36, 42, 1.45),
        f'<path d="M72 34l4 -3M73 42h5M72 50l4 3" stroke="{PURPLE_D}" stroke-width="2.2" stroke-linecap="round"/>',
    ),
    # Mostrar o pote: Noa levanta o pote de geleia fechado.
    'jar': card(
        body(24, 54, 20, 18),
        head(24, 42, 10),
        arm(31, 58, 46, 60),
        f'<rect x="40" y="18" width="26" height="8" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M42 26h22v28q0 5 -5 5h-12q-5 0 -5 -5z" fill="#f4fbfd" stroke="{PURPLE_D}" {LINE}/>',
        f'<path d="M44 34h18v20q0 3 -3 3h-12q-3 0 -3 -3z" fill="{JAM}"/>',
        f'<rect x="46" y="40" width="14" height="9" rx="2" fill="{WHITE}" stroke="{JAM_D}" stroke-width="1.2"/>',
        f'<circle cx="53" cy="44.5" r="2.4" fill="{JAM}"/>',
        f'<path d="M45 30v10" stroke="{WHITE}" stroke-width="2" stroke-linecap="round"/>',
        f'<circle cx="47" cy="60" r="4" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>',
    ),
    # Acenar / tchau: Noa com a mão levantada, balançando.
    'wave': card(
        body(32, 54, 24, 20),
        head(32, 40, 12),
        arm(42, 58, 54, 36),
        open_hand(56, 34, 0.9, 12),
        f'<path d="M66 14q6 6 4 14M71 9q9 9 6 21" fill="none" stroke="{PURPLE_D}" stroke-width="2.4" stroke-linecap="round"/>',
    ),
    # Eu quero: Noa estica o braço e a mão para pegar algo.
    'want': card(
        body(26, 54, 22, 20),
        head(26, 40, 11),
        arm(34, 58, 50, 48),
        open_hand(56, 50, 0.85, 80),
        f'<path d="M66 28l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.2" stroke-linejoin="round"/>',
    ),
    # Eu não quero / agora não: Noa calmo, com a palma da mão para a frente.
    'stop': card(
        body(30, 56, 24, 18),
        head(30, 42, 12, mouth='flat'),
        open_hand(58, 56, 1.15),
        bg=PEACH,
    ),
    # Maçã vermelha com folha e brilho.
    'apple': card(
        f'<path d="M40 26q-10 -6 -18 2q-8 10 -2 24q6 14 14 12q4 -1 6 -1t6 1q8 2 14 -12q6 -14 -2 -24q-8 -8 -18 -2z" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>',
        f'<path d="M40 26q0 -8 4 -12" fill="none" stroke="{WOOD_D}" stroke-width="2.5" stroke-linecap="round"/>',
        f'<path d="M43 18q8 -8 16 -3q-8 7 -16 3z" fill="{GREEN}" stroke="{GREEN_D}" stroke-width="1.5" stroke-linejoin="round"/>',
        f'<path d="M26 34q-3 6 -1 12" fill="none" stroke="#f8c4b8" stroke-width="3" stroke-linecap="round"/>',
    ),
    # Pão: pão de forma com casca dourada e miolo claro.
    'bread': card(
        f'<path d="M18 40q-6 -2 -6 -9q0 -11 14 -11h28q14 0 14 11q0 7 -6 9v20q0 4 -4 4H22q-4 0 -4 -4z" fill="#d99a52" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M23 40q-5 -2 -5 -8q0 -7 10 -7h24q10 0 10 7q0 6 -5 8v18q0 2 -2 2H25q-2 0 -2 -2z" fill="#fbe3b0"/>',
        f'<circle cx="32" cy="42" r="1.2" fill="#e9c98f"/><circle cx="46" cy="48" r="1.2" fill="#e9c98f"/><circle cx="38" cy="53" r="1.2" fill="#e9c98f"/>',
    ),
    # Banana amarela com ponta marrom.
    'banana': card(
        f'<path d="M20 30q2 26 26 30q14 2 22 -6q-2 -4 -6 -2q-10 6 -20 0q-14 -8 -16 -24z" fill="{YELLOW}" stroke="{YELLOW_D}" {LINE}/>',
        f'<path d="M26 34q4 16 18 21" fill="none" stroke="#fbe08f" stroke-width="2.5" stroke-linecap="round"/>',
        f'<path d="M17 30l4 -6 4 5z" fill="{WOOD_D}" stroke="{WOOD_D}" stroke-width="1.5" stroke-linejoin="round"/>',
        f'<path d="M66 54l3 -1" stroke="{WOOD_D}" stroke-width="3" stroke-linecap="round"/>',
    ),
}


def main():
    for name, content in CARDS.items():
        (OUT / f'{name}.svg').write_text(content, encoding='utf-8', newline='\n')
    print(f'{len(CARDS)} pictogramas em {OUT}')


if __name__ == '__main__':
    main()
