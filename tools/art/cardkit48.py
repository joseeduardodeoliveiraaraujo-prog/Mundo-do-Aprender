"""Peças dos cartões-vinheta em pixel art (48×40): Noa, amigos, rostos e mãos (cenários em scenes48.py).

Novo formato aprovado em design/mundo-aprender.pen (quadro "02 · Novo cartão"):
a imagem inteira é a janela da cena, mostrada a 3× (144×120) ou 2× (96×80).
Mesma paleta, contorno (#6b4b5b) e luz (de cima/esquerda, 3 tons) do jogo,
por meio de tools/closeup/pixkit.py. Usado por draw_cards48.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'closeup'))
from pixkit import Image, shape, ellipse, rect, rrect, rgba, OUTLINE  # noqa: E402,F401
from cardkit import (  # noqa: E402,F401
    SKIN, ADULT_SKIN, HAIR, ADULT_HAIR, SHIRT, CORAL, RED, YELLOW, GREEN, LEAF, PURPLE, BLUE,
    NAVY, WOOD, WHITE, GLASS, WATER, GRAY, ORANGE,
)

W, H = 48, 40
INKS = {
    'o': OUTLINE[:3], 'k': (52, 40, 56), 'w': (255, 255, 255), 'c': (238, 150, 140),
    's': SKIN[0], 'S': SKIN[1], 'l': SKIN[2], 'h': HAIR[0], 'H': HAIR[1], 'j': HAIR[2],
    'a': ADULT_SKIN[0], 'A': ADULT_SKIN[1], 'm': (150, 56, 66), 'y': YELLOW[0], 'b': WATER[0],
    'B': WATER[1], 'r': RED[0], 'e': GRAY[1], 'n': NAVY[0], 'u': (255, 248, 214),
}


def sprite(img, x, y, rows):
    """Desenho em texto: uma linha por fileira; '.' é transparente."""
    for dy, row in enumerate(rows):
        for dx, char in enumerate(row):
            if char != '.' and 0 <= x + dx < W and 0 <= y + dy < H:
                img.putpixel((x + dx, y + dy), rgba(INKS[char]))


def put(img, color, *points):
    for point in points:
        img.putpixel(point, rgba(color))


# ---------- Pessoas (corpo inteiro, cabeça grande: 26 px de altura) ----------
# Cabeça 16×14 desenhada pixel a pixel. Letras de cabelo (h, H, j) e de pele (s, S, l)
# trocam de cor conforme a pessoa; o rosto (linhas 8 a 11) muda com a expressão.
HAIR_SWEPT = [  # Noa: franja para o lado, com brilho
    '....oooooooo....',
    '..oojjjhhhhhoo..',
    '.ojjhhhhhhhhhhho',
    'ojhhhhhhhhhhhhho',
    'ohhhhhhhhhhhhhHo',
    'ohhhhHHhhhhhhHHo',
    'ohhHsssHhHssssHo',
    'oHslssssssssssSo',
]
HAIR_SHORT = [  # Caio: cabelo curto, franja reta
    '....oooooooo....',
    '..oohhhhhhhhoo..',
    '.ohjjhhhhhhhhhho',
    'ohjhhhhhhhhhhhho',
    'ohhhhhhhhhhhhhho',
    'ohhhhhhhhhhhhhHo',
    'ohhHssssssssHhho',
    'oHslssssssssssSo',
]
CHIN = ['..oSSssssssSSo..', '....oooooooo....']
EYES = {
    'open': ['ossskwsssskwssSo', 'ossskksssskkssSo'],
    'closed': ['osssssssssssssSo', 'ossskksssskkssSo'],
    'side': ['osssskwsssskwsSo', 'osssskksssskksSo'],  # olhando para o lado (direita)
    'narrow': ['osssssssssssssSo', 'ossskwsssswkssSo'],  # semicerrados (bravo)
}
MOUTHS = {  # linhas 10 e 11: bochechas e boca
    'smile': ['osccssksskssccSo', '.oSsssskkssssSo.'],
    'grin': ['osccsskmmkssccSo', '.oSsssskkssssSo.'],
    'small': ['osccssssssssccSo', '.oSsssskkssssSo.'],
    'frown': ['osccssskksssccSo', '.oSssskssksssSo.'],
    'flat': ['osccssssssssccSo', '.oSssskkkksssSo.'],
    'oh': ['osccssskksssccSo', '.oSssskmmksssSo.'],
    'side': ['osccssssssssccSo', '.oSsssssskksSSo.'],
    'wavy': ['osccssskskssccSo', '.oSsssksksssSSo.'],
    'grumpy': ['osccsskkkkssccSo', '.oSssskssksssSo.'],
}
BROWS = {  # pixels (coluna, linha) da sobrancelha, na cor do contorno (aparece em qualquer pele)
    'calm': (),  # rosto tranquilo: sem sobrancelha, as outras expressões se destacam
    'up': ((3, 8), (4, 7), (5, 7), (10, 7), (11, 7), (12, 8)),  # arcos acima dos olhos
    'worried': ((4, 7), (5, 6), (10, 6), (11, 7)),
    'cross': ((3, 7), (4, 7), (5, 8), (12, 7), (11, 7), (10, 8)),  # inclinadas para o centro
    'one': ((4, 7), (5, 7), (10, 6), (11, 6)),
}
# Expressão = olhos + boca + sobrancelhas. Nomes em inglês; o texto para a criança fica nos dados.
FACES = {
    'smile': ('open', 'smile', 'calm'),      # feliz, tranquilo
    'open': ('open', 'grin', 'up'),          # animado
    'hopeful': ('open', 'smile', 'up'),      # pedindo, esperançoso
    'calm': ('open', 'small', 'calm'),       # neutro
    'closed': ('closed', 'small', 'calm'),   # dormindo
    'sad': ('open', 'frown', 'worried'),     # triste
    'worried': ('open', 'flat', 'worried'),  # preocupado, incomodado
    'surprised': ('open', 'oh', 'up'),       # surpreso
    'tired': ('closed', 'oh', 'worried'),    # cansado (bocejo)
    'thinking': ('side', 'side', 'one'),     # pensando
    'angry': ('narrow', 'grumpy', 'cross'),  # bravo, frustrado
    'scared': ('open', 'wavy', 'worried'),   # com medo
    'glum': ('side', 'flat', 'worried'),     # olhando para o lado, boca reta (não está sorrindo)
}


def head(img, x, y, skin=SKIN, hair=HAIR, face='smile', bun=False, style='swept'):
    """Cabeça 16×14 sobre o corpo de canto (x, y). `bun`: coque no alto (como a Gabi)."""
    if bun:
        shape(img, hair, ellipse((x + 4, y - 7, x + 9, y - 2)))
    eyes, mouth, brows = FACES[face]
    rows = (HAIR_SWEPT if style == 'swept' else HAIR_SHORT) + EYES[eyes] + MOUTHS[mouth] + CHIN
    colors = {'s': skin[0], 'S': skin[1], 'l': skin[2], 'h': hair[0], 'H': hair[1], 'j': hair[2]}
    for dy, row in enumerate(rows):
        for dx, char in enumerate(row):
            px, py = x - 1 + dx, y - 2 + dy
            if char != '.' and 0 <= px < img.width and 0 <= py < img.height:
                img.putpixel((px, py), rgba(colors.get(char) or INKS[char]))
    for dx, dy in BROWS[brows]:
        img.putpixel((x - 1 + dx, y - 2 + dy), OUTLINE)


def body(img, x, y, shirt=SHIRT, pants=NAVY):
    """Tronco, calça e sapatos abaixo da cabeça (canto da cabeça em x, y). Pés em y + 25."""
    shape(img, pants, rect((x + 3, y + 18, x + 10, y + 22)))
    shape(img, shirt, rrect((x + 2, y + 11, x + 11, y + 19), 2))
    shape(img, ((126, 90, 66), (100, 70, 54), (150, 112, 84)), rect((x + 2, y + 22, x + 5, y + 24)), rect((x + 8, y + 22, x + 11, y + 24)))
    put(img, OUTLINE, (x + 6, y + 20), (x + 7, y + 20), (x + 6, y + 21), (x + 7, y + 21))  # entre as pernas


HAND_OPEN = [  # mão aberta, palma para a frente, polegar à direita (8×8)
    '.o.o.o..',
    'olololo.',
    'osososo.',
    'osssssoo',
    'ossssslo',
    'osssssSo',
    '.oSSSSo.',
    '..oooo..',
]


def open_hand(img, x, y):
    sprite(img, x, y, HAND_OPEN)


def hand(img, x, y, skin=SKIN):
    """Mão redonda 3×3 com contorno."""
    shape(img, skin, rect((x, y, x + 2, y + 2)))


def sleeve(img, x0, y0, x1, y1, shirt=SHIRT):
    shape(img, shirt, rect((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))))


def person(img, x, y, face='smile', skin=SKIN, hair=HAIR, shirt=SHIRT, pants=NAVY, bun=False,
           arms=('down', 'down'), style='swept'):
    """Pessoa em pé: cabeça em (x, y), pés na linha y + 24.

    `arms` (esquerdo, direito): 'down' desenha o braço caído; None deixa para quem chama.
    """
    body(img, x, y, shirt, pants)
    for side, pose in zip((0, 11), arms):
        if pose == 'down':
            sleeve(img, x + side, y + 12, x + side + 2, y + 15, shirt)
            hand(img, x + side, y + 16, skin)
    head(img, x, y, skin, hair, face, bun, style)


def paste(img, layer, x, y):
    """Cola uma camada na cena; recorta o que sai pelas bordas (posição pode ser negativa)."""
    left, top = max(0, -x), max(0, -y)
    img.alpha_composite(layer.crop((left, top, layer.width, layer.height)), (x + left, y + top))
