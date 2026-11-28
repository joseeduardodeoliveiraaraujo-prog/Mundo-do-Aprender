"""Peças dos cartões em pixel art (32×32): fundo redondo, Noa, adulto, mãos e objetos comuns.

Mesma paleta, contorno (#6b4b5b) e luz (de cima/esquerda, 3 tons) do jogo, por meio
de tools/closeup/pixkit.py. Detalhes pequenos (olhos, dedos, brilhos) vão pixel a
pixel com `sprite`, num desenho em texto: cada letra é uma cor da paleta `INKS`.
Usado por draw_cards.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'closeup'))
from pixkit import Image, shape, ellipse, rect, rrect, rgba, OUTLINE  # noqa: E402,F401

S = 32

# Cores: (base, sombra, luz)
SKY = ((222, 240, 246), (204, 228, 238), (236, 248, 250))
LILAC = ((236, 228, 248), (222, 210, 242), (246, 240, 252))
PEACH = ((248, 228, 220), (238, 210, 200), (252, 240, 234))
SKIN = ((240, 190, 130), (214, 156, 102), (250, 212, 162))
ADULT_SKIN = ((176, 116, 72), (146, 92, 56), (198, 140, 96))
HAIR = ((112, 72, 50), (88, 56, 42), (140, 96, 66))
ADULT_HAIR = ((60, 46, 50), (44, 34, 40), (86, 70, 74))
SHIRT = ((140, 201, 218), (100, 168, 190), (180, 224, 236))
CORAL = ((236, 140, 120), (204, 108, 92), (246, 176, 156))
RED = ((214, 94, 86), (176, 68, 66), (236, 132, 120))
YELLOW = ((244, 194, 91), (214, 160, 60), (252, 222, 140))
GREEN = ((156, 204, 138), (112, 168, 104), (196, 228, 176))
LEAF = ((112, 168, 104), (82, 132, 82), (156, 204, 138))
PURPLE = ((196, 168, 234), (160, 130, 206), (222, 204, 246))
BLUE = ((126, 166, 224), (96, 132, 196), (164, 194, 238))
NAVY = ((70, 100, 150), (52, 76, 120), (100, 130, 180))
WOOD = ((196, 154, 108), (170, 121, 89), (220, 185, 138))
BREAD = ((226, 168, 96), (196, 136, 72), (240, 196, 132))
CRUMB = ((250, 228, 180), (236, 206, 150), (255, 242, 210))
WHITE = ((250, 246, 236), (222, 216, 204), (255, 255, 255))
GLASS = ((232, 244, 250), (200, 224, 236), (255, 255, 255))
WATER = ((124, 195, 221), (92, 164, 196), (168, 220, 236))
GRAY = ((190, 196, 208), (156, 164, 180), (220, 224, 232))
ORANGE = ((240, 160, 80), (210, 126, 56), (250, 192, 124))

# Letras dos desenhos em texto (`sprite`)
INKS = {
    'k': (40, 36, 52), 'o': OUTLINE[:3], 'w': (255, 255, 255), 'c': (238, 150, 140),
    's': SKIN[0], 'S': SKIN[1], 'l': SKIN[2], 'a': ADULT_SKIN[0], 'A': ADULT_SKIN[1],
    'h': HAIR[0], 'H': HAIR[1], 'y': YELLOW[0], 'Y': YELLOW[1], 'b': WATER[0], 'B': WATER[1],
    'r': RED[0], 'R': RED[1], 'g': LEAF[0], 'G': LEAF[1], 'p': PURPLE[1], 'P': (110, 80, 160),
    'n': NAVY[0], 'm': (150, 56, 66), 'e': GRAY[1], 'd': WOOD[1], 'D': (126, 90, 66),
}


def card(bg=SKY):
    """Cartão vazio: círculo de fundo suave, sem contorno."""
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    shape(img, bg, ellipse((0, 0, S - 1, S - 1)), outline=False)
    return img


def sprite(img, x, y, rows):
    """Desenho em texto: uma linha por fileira; '.' é transparente."""
    for dy, row in enumerate(rows):
        for dx, char in enumerate(row):
            if char != '.':
                img.putpixel((x + dx, y + dy), rgba(INKS[char]))


def dots(img, color, *points):
    for point in points:
        img.putpixel(point, rgba(color))


# ---------- Noa ----------
FACES = {  # linhas 6 a 10 do rosto (12 px de largura)
    'smile': ['...k....k...', '...k....k...', '..c......c..', '....k..k....', '.....kk.....'],
    'flat': ['...k....k...', '...k....k...', '..c......c..', '....kkkk....', '............'],
    'closed': ['............', '..kk....kk..', '..c......c..', '....k..k....', '.....kk.....'],
    'open': ['...k....k...', '...k....k...', '..c......c..', '....kmmk....', '.....kk.....'],
}


def noa_head(img, x, y, face='smile'):
    """Cabeça do Noa (12×12, canto em x, y): cabelo castanho com franja para o lado."""
    shape(img, SKIN, ellipse((x, y, x + 11, y + 11)))
    shape(img, HAIR, ellipse((x, y - 1, x + 11, y + 5)), rect((x, y + 2, x + 1, y + 6)))
    shape(img, SKIN, rect((x + 4, y + 4, x + 9, y + 5)), outline=False)
    sprite(img, x, y + 6, FACES[face])


def noa_body(img, x, y, w=14, h=9, colors=SHIRT):
    """Tronco do Noa: camiseta com cantos arredondados (canto em x, y)."""
    shape(img, colors, rrect((x, y, x + w - 1, y + h + 6), 3))


def noa(img, x, y, face='smile', w=14):
    """Noa de meio corpo: cabeça (12 px) em cima e tronco embaixo; canto em x, y."""
    noa_body(img, x, y + 11, w)
    noa_head(img, x + (w - 12) // 2, y, face)


def adult(img, x, y, colors=CORAL):
    """Adulta (como a Gabi), cabeça 12×12 com canto em x, y: pele morena, cabelo escuro em coque."""
    shape(img, colors, rrect((x - 1, y + 11, x + 12, y + 28), 3))
    shape(img, ADULT_HAIR, ellipse((x + 3, y - 5, x + 8, y)))
    shape(img, ADULT_SKIN, ellipse((x, y, x + 11, y + 11)))
    shape(img, ADULT_HAIR, ellipse((x, y - 1, x + 11, y + 5)))
    shape(img, ADULT_SKIN, rect((x + 3, y + 4, x + 8, y + 5)), outline=False)
    sprite(img, x, y + 6, ['...k....k...', '...k....k...', '............', '....k..k....', '.....kk.....'])


# ---------- Mãos ----------
HAND_OPEN = [  # palma para a frente, dedos para cima (7×9)
    '.o.o.o.',
    'oslslso',
    'oslslso',
    'osssssoo',
    'ossssssso',
    'osssssSo.',
    'ossssSo..',
    '.oSSSo...',
    '..ooo....',
]
HAND_POINT = [  # punho com o indicador para a direita (12×7)
    '..ooo.......',
    '.osssoooooo.',
    'ossssllllllo',
    'osssssoooooo',
    'osSsssSo....',
    'osSSSSSo....',
    '.oooooo.....',
]
FIST = [  # mão fechada segurando algo (6×6)
    '.oooo.',
    'osslso',
    'ossSso',
    'osSSso',
    'oSSSSo',
    '.oooo.',
]


def hand_open(img, x, y):
    sprite(img, x, y, HAND_OPEN)


def hand_point(img, x, y):
    sprite(img, x, y, HAND_POINT)


def fist(img, x, y):
    sprite(img, x, y, FIST)


def arm(img, x1, y1, x2, y2, width=2):
    """Braço reto (pele) com contorno, de (x1, y1) a (x2, y2)."""
    cells = set()
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    for i in range(steps + 1):
        cx = round(x1 + (x2 - x1) * i / steps)
        cy = round(y1 + (y2 - y1) * i / steps)
        for dx in range(width):
            for dy in range(width):
                cells.add((cx + dx, cy + dy))
    from pixkit import paint
    paint(img, cells, SKIN)


QUESTION = ['.nnn.', 'n...n', '...n.', '..n..', '.....', '..n..']
