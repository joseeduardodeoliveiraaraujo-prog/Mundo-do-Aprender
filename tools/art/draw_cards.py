"""Cartões ANTIGOS em pixel art (32×32) da rotina e da comunicação, guardados como referência.

Substituídos no app pelos cartões-vinheta 48×40 (tools/art/build_cards48.py). Este script
grava em design/assets/cards-32/, para não apagar os cartões novos de assets/images/cards/.

Cada cartão mostra o Noa fazendo a ação ou o gesto, ou o objeto bem grande,
com a paleta, o contorno e a luz do jogo (cardkit.py). Sem texto na imagem.
Mostrados em 2× (64 px) ou 4× (128 px), sempre sem borrar.

Uso, na pasta do projeto:  python tools/art/draw_cards.py [previa.png]
"""
import math
import sys
from pathlib import Path

from cardkit import (  # noqa: F401
    S, Image, shape, ellipse, rect, rrect, rgba, OUTLINE, INKS,
    SKY, LILAC, PEACH, SKIN, ADULT_SKIN, HAIR, SHIRT, CORAL, RED, YELLOW, GREEN, LEAF, PURPLE, BLUE, NAVY,
    WOOD, BREAD, CRUMB, WHITE, GLASS, WATER, GRAY, ORANGE,
    card, sprite, dots, noa_head, noa_body, noa, adult, hand_open, fist, arm, QUESTION,
)
from pixkit import mask_of, paint  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'design/assets/cards-32'
CARDS = {}


def drawing(name):
    def register(fn):
        CARDS[name] = fn
        return fn
    return register


def union(img, colors, *parts, outline=True):
    return shape(img, colors, *parts, outline=outline)


def big_hand(img, x, y, colors=SKIN):
    """Mão aberta grande (15×16), palma para a frente: 4 dedos separados e o polegar à esquerda."""
    fingers = [(0, 4), (4, 1), (8, 0), (12, 3)]
    parts = [rrect((x + fx, y + top, x + fx + 2, y + 9), 1) for fx, top in fingers]
    parts.append(rrect((x, y + 7, x + 14, y + 15), 3))
    union(img, colors, *parts, rrect((x - 4, y + 8, x + 2, y + 11), 1))


STAR = ['..y..', '.yyy.', 'yyyyy', '.yYy.', '.y.y.']
CHECK = ['.......G', '......Gg', '.....Gg.', 'G...Gg..', 'gG.Gg...', '.gGg....', '..g.....']


# ---------- Comunicação ----------
@drawing('water')
def water():
    img = card(LILAC)
    noa(img, 3, 10)
    union(img, GLASS, rect((18, 9, 26, 26)))
    union(img, WATER, rect((19, 15, 25, 25)), outline=False)
    dots(img, (255, 255, 255), (20, 11), (20, 12), (20, 13), (20, 17), (20, 18))
    fist(img, 14, 19)
    union(img, WATER, ellipse((19, 2, 24, 7)), rect((21, 1, 22, 3)))
    return img


@drawing('point')
def point():
    img = card(LILAC)
    union(img, SHIRT, rect((2, 11, 8, 21)))
    union(img, SKIN, rrect((7, 10, 17, 22), 3), rrect((14, 10, 28, 14), 2))
    union(img, SKIN, rrect((10, 7, 16, 11), 2))
    dots(img, SKIN[1], (11, 16), (12, 16), (13, 16), (14, 16), (11, 19), (12, 19), (13, 19), (14, 19))
    sprite(img, 28, 7, ['.P', 'P.', '..', '..', '..', 'PP', '..', '..', '..', 'P.', '.P'])
    return img


@drawing('jar')
def jar():
    img = card(LILAC)
    noa(img, 2, 11)
    union(img, WOOD, rect((17, 5, 28, 9)))
    union(img, GLASS, rrect((17, 9, 28, 26), 2))
    union(img, RED, rect((18, 13, 27, 25)), outline=False)
    union(img, WHITE, rect((19, 14, 26, 20)))
    sprite(img, 21, 15, ['.gg.', 'rrrr', 'rrrr', '.rr.'])
    dots(img, (255, 255, 255), (19, 11), (19, 12))
    fist(img, 13, 20)
    return img


@drawing('wave')
def wave():
    img = card(LILAC)
    noa(img, 3, 11)
    arm(img, 13, 22, 17, 17)
    big_hand(img, 15, 2)
    sprite(img, 27, 3, ['P..', '.P.', '.P.', '.P.', 'P..'])
    sprite(img, 29, 2, ['P.', '.P', '.P', '.P', '.P', 'P.'])
    return img


@drawing('want')
def want():
    img = card(LILAC)
    noa(img, 2, 11, face='open')
    arm(img, 12, 22, 19, 17)
    big_hand(img, 17, 6)
    sprite(img, 25, 1, STAR)
    return img


@drawing('stop')
def stop():
    img = card(PEACH)
    noa(img, 2, 11, face='flat')
    arm(img, 12, 23, 16, 21)
    big_hand(img, 15, 8)
    return img


@drawing('apple')
def apple():
    img = card(LILAC)
    union(img, RED, ellipse((5, 8, 18, 27)), ellipse((13, 8, 26, 27)))
    union(img, WOOD, rect((15, 3, 16, 9)))
    union(img, LEAF, ellipse((17, 2, 25, 7)))
    dots(img, RED[2], (8, 12), (8, 13), (7, 14), (7, 15), (7, 16))
    return img


@drawing('bread')
def bread():
    img = card(LILAC)
    union(img, BREAD, ellipse((4, 4, 27, 16)), rect((6, 10, 25, 27)))
    union(img, CRUMB, ellipse((7, 7, 24, 15)), rect((8, 11, 23, 25)), outline=False)
    dots(img, BREAD[1], (12, 15), (19, 18), (14, 21), (20, 23))
    return img


@drawing('banana')
def banana():
    img = card(LILAC)
    cells = mask_of(S, S, lambda d: d.ellipse((3, -8, 28, 26), fill=1)) - mask_of(S, S, lambda d: d.ellipse((4, -15, 27, 17), fill=1))
    paint(img, {(x, y) for x, y in cells if y >= 8}, YELLOW)
    sprite(img, 3, 9, ['DD', 'DD', 'D.'])
    sprite(img, 27, 9, ['.D', 'DD'])
    return img


def beach_ball(img, x, y, size):
    """Bola de praia: gomos vermelho e azul, centro amarelo e brilho."""
    union(img, WHITE, ellipse((x, y, x + size, y + size)))
    q = size // 4
    union(img, RED, ellipse((x + 2, y + 1, x + q + 3, y + size - 1)), outline=False)
    union(img, BLUE, ellipse((x + size - q - 3, y + 1, x + size - 2, y + size - 1)), outline=False)
    m = size // 2
    union(img, YELLOW, ellipse((x + m - 2, y + m - 2, x + m + 2, y + m + 2)), outline=False)
    dots(img, (255, 255, 255), (x + 4, y + 3), (x + 5, y + 3), (x + 4, y + 4))


@drawing('ball')
def ball():
    img = card(LILAC)
    beach_ball(img, 5, 5, 21)
    return img


@drawing('call-adult')
def call_adult():
    img = card(LILAC)
    noa(img, 2, 11, face='open')
    sprite(img, 13, 13, ['P.', '.P', '.P', 'P.'])
    sprite(img, 15, 12, ['P..', '.P.', '..P', '..P', '.P.', 'P..'])
    adult(img, 20, 8)
    return img


@drawing('car')
def car():
    img = card(LILAC)
    union(img, BLUE, rrect((9, 9, 22, 17), 3))
    union(img, GLASS, rect((12, 11, 15, 15)), rect((17, 11, 20, 15)))
    union(img, RED, rrect((4, 15, 27, 23), 3))
    union(img, GRAY, ellipse((7, 20, 13, 26)), ellipse((19, 20, 25, 26)))
    dots(img, YELLOW[0], (26, 17), (26, 18))
    return img


@drawing('cover-ears')
def cover_ears():
    img = card(LILAC)
    noa_body(img, 9, 21, 14, 9)
    union(img, SKIN, ellipse((7, 6, 24, 23)))
    union(img, HAIR, ellipse((7, 4, 24, 15)), rect((7, 9, 10, 13)))
    union(img, SKIN, rect((11, 12, 20, 20)), outline=False)
    sprite(img, 11, 14, ['.kk...kk.', '.........', 'c.......c', '...kkk...'])
    big_hand_side(img, 2, 9)
    big_hand_side(img, 22, 9, flip=True)
    sprite(img, 0, 6, ['Y', '.', 'Y'])
    return img


def big_hand_side(img, x, y, flip=False):
    """Mão em pé, encostada na orelha (7×11)."""
    union(img, SKIN, rrect((x, y, x + 6, y + 11), 3))
    for i in range(3):
        img.putpixel((x + (4 if not flip else 2), y + 3 + i * 2), rgba(SKIN[1]))


@drawing('hello')
def hello():
    img = card(LILAC)
    noa(img, 2, 12)
    union(img, WHITE, rrect((14, 2, 29, 13), 3), lambda d: d.polygon([(16, 12), (19, 12), (15, 16)], fill=1))
    sprite(img, 18, 4, ['.o.o.o.', 'oslslso', 'osssssoo', 'osssssso', '.oSSSo..', '..ooo...'])
    return img


@drawing('hug')
def hug():
    img = card(LILAC)
    adult(img, 15, 6)
    noa(img, 4, 11)
    arm(img, 12, 22, 22, 22)
    fist(img, 20, 20)
    sprite(img, 12, 2, ['.r.r.', 'rrrrr', '.rrr.', '..r..'])
    return img


@drawing('hurt')
def hurt():
    img = card(LILAC)
    noa_body(img, 9, 21, 14, 9)
    union(img, SKIN, ellipse((7, 4, 24, 21)))
    union(img, HAIR, ellipse((7, 2, 24, 13)), rect((7, 7, 10, 11)))
    union(img, SKIN, rect((11, 10, 20, 18)), outline=False)
    sprite(img, 11, 12, ['kk....kk.', '..k..k...', 'b........', 'b..kkk...', '..k...k..'])
    union(img, CRUMB, rrect((18, 14, 23, 17), 1))
    dots(img, CRUMB[1], (20, 15), (21, 16))
    return img


@drawing('noise')
def noise():
    img = card(LILAC)
    union(img, GRAY, rect((4, 12, 9, 20)), lambda d: d.polygon([(9, 12), (16, 5), (16, 27), (9, 20)], fill=1))
    sprite(img, 19, 12, ['P.', '.P', '.P', '.P', '.P', '.P', 'P.'])
    sprite(img, 22, 9, ['P..', '.P.', '..P', '..P', '..P', '..P', '..P', '..P', '..P', '.P.', 'P..'])
    sprite(img, 25, 6, ['P...', '.P..', '..P.', '..P.', '...P', '...P', '...P', '...P', '...P', '...P', '...P', '..P.', '..P.', '.P..', 'P...'])
    return img


@drawing('pause')
def pause():
    img = card(LILAC)
    union(img, BLUE, rrect((6, 6, 25, 25), 5))
    union(img, WHITE, rrect((11, 10, 14, 21), 1), rrect((17, 10, 20, 21), 1))
    return img


@drawing('push')
def push():
    img = card(LILAC)
    noa(img, 1, 11)
    arm(img, 11, 21, 15, 20)
    union(img, WOOD, rect((16, 10, 29, 26)))
    for y in (14, 18, 22):
        for x in range(17, 29):
            img.putpixel((x, y), rgba(WOOD[1]))
    sprite(img, 14, 18, FIST_SIDE)
    return img


FIST_SIDE = ['.ooo', 'osso', 'osSo', '.ooo']


@drawing('puzzle')
def puzzle():
    img = card(LILAC)
    filled = (mask_of(S, S, lambda d: d.rectangle((7, 10, 22, 25), fill=1))
              | mask_of(S, S, lambda d: d.ellipse((12, 4, 18, 11), fill=1))
              | mask_of(S, S, lambda d: d.ellipse((21, 14, 28, 20), fill=1)))
    filled -= mask_of(S, S, lambda d: d.ellipse((5, 14, 11, 20), fill=1))
    paint(img, filled, GREEN)
    return img


@drawing('quiet')
def quiet():
    img = card(LILAC)
    noa_body(img, 9, 22, 14, 8)
    union(img, SKIN, ellipse((7, 4, 24, 22)))
    union(img, HAIR, ellipse((7, 2, 24, 13)), rect((7, 7, 10, 11)))
    union(img, SKIN, rect((11, 10, 20, 19)), outline=False)
    sprite(img, 11, 12, ['.kk..kk..', '.........', 'c.......c', '...kkk...'])
    union(img, SKIN, rrect((14, 11, 17, 25), 1))
    union(img, SKIN, rrect((12, 19, 19, 26), 2))
    return img


@drawing('raise-hand')
def raise_hand():
    img = card(LILAC)
    noa(img, 3, 13)
    arm(img, 14, 23, 16, 14)
    big_hand(img, 14, 1)
    return img


@drawing('yes')
def yes():
    img = card(LILAC)
    noa(img, 2, 10)
    union(img, GREEN, lambda d: d.line([(16, 16), (20, 21), (28, 7)], fill=1, width=4))
    return img


# ---------- Rotina usada nas conversas ----------
@drawing('ask')
def ask():
    img = card(SKY)
    adult(img, 19, 9)
    noa(img, 3, 14)
    arm(img, 4, 23, 3, 16)
    hand_open(img, 0, 8)
    union(img, WHITE, rrect((8, 1, 19, 10), 3), lambda d: d.polygon([(10, 9), (13, 9), (9, 13)], fill=1))
    sprite(img, 12, 3, QUESTION)
    return img


@drawing('hourglass')
def hourglass():
    img = card(SKY)
    union(img, WOOD, rect((7, 3, 24, 6)), rect((7, 25, 24, 28)))
    union(img, GLASS, lambda d: d.polygon([(9, 6), (22, 6), (17, 15), (17, 16), (22, 25), (9, 25), (14, 16), (14, 15)], fill=1))
    union(img, YELLOW, lambda d: d.polygon([(12, 9), (19, 9), (16, 13), (15, 13)], fill=1), outline=False)
    union(img, YELLOW, lambda d: d.polygon([(11, 24), (15, 19), (16, 19), (20, 24)], fill=1), outline=False)
    dots(img, YELLOW[1], (15, 15), (15, 17))
    return img


@drawing('snack')
def snack():
    img = card(SKY)
    union(img, YELLOW, rect((20, 9, 27, 25)))
    sprite(img, 23, 4, ['...e', '..e.', '.e..', '.e..', '.e..'])
    union(img, RED, ellipse((21, 15, 25, 19)))
    union(img, BREAD, ellipse((3, 15, 18, 22)))
    union(img, LEAF, rect((3, 21, 18, 22)), outline=False)
    union(img, BREAD, rrect((3, 23, 18, 26), 1))
    union(img, RED, ellipse((7, 5, 15, 13)))
    dots(img, INKS['D'], (11, 3), (11, 4), (12, 2))
    dots(img, RED[2], (9, 7), (9, 8))
    return img


@drawing('sleep')
def sleep():
    img = card(SKY)
    union(img, YELLOW, ellipse((19, 3, 28, 12)))
    union(img, SKY, ellipse((22, 1, 31, 10)), outline=False)
    sprite(img, 7, 5, STAR)
    dots(img, YELLOW[0], (15, 4))
    union(img, WOOD, rect((3, 12, 5, 27)), rect((26, 18, 28, 27)))
    union(img, WHITE, rect((4, 19, 27, 23)))
    union(img, WHITE, rrect((5, 14, 13, 19), 2))
    noa_head(img, 6, 11, face='closed')
    union(img, BLUE, rrect((12, 15, 27, 21), 3))
    return img


@drawing('rest')
def rest():
    img = card(SKY)
    union(img, GREEN, rrect((4, 10, 27, 21), 3))
    noa(img, 10, 9, face='closed')
    union(img, GREEN, rrect((2, 18, 29, 25), 2))
    union(img, GREEN, rrect((1, 14, 6, 25), 2), rrect((25, 14, 30, 25), 2))
    union(img, LEAF, rect((4, 25, 5, 27)), rect((26, 25, 27, 27)))
    return img


@drawing('play')
def play():
    img = card(SKY)
    noa(img, 2, 10)
    beach_ball(img, 16, 6, 13)
    fist(img, 14, 18)
    return img


# ---------- Rotina ----------
def pencil(img, x0, y0, x1, y1, colors=YELLOW, width=4):
    """Lápis reto de (x0, y0) (borracha) até (x1, y1) (ponta)."""
    length = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    nx, ny = -uy * width / 2, ux * width / 2
    bx, by = x1 - ux * 5, y1 - uy * 5
    ex, ey = x0 + ux * 3, y0 + uy * 3
    union(img, CORAL, lambda d: d.polygon([(x0 + nx, y0 + ny), (ex + nx, ey + ny), (ex - nx, ey - ny), (x0 - nx, y0 - ny)], fill=1))
    union(img, colors, lambda d: d.polygon([(ex + nx, ey + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ex - nx, ey - ny)], fill=1))
    union(img, CRUMB, lambda d: d.polygon([(bx + nx, by + ny), (x1, y1), (bx - nx, by - ny)], fill=1))
    img.putpixel((round(x1 - ux), round(y1 - uy)), rgba(INKS['k']))


def sink(img, y=17):
    """Pia branca com a torneira à direita."""
    union(img, GRAY, rect((21, y - 7, 23, y)), rect((17, y - 7, 23, y - 5)))
    union(img, WHITE, lambda d: d.chord((4, y - 8, 27, y + 12), 0, 180, fill=1))


def drops(img, *points):
    for x, y in points:
        sprite(img, x, y, ['.b', 'bB'])


def bubbles(img, *circles):
    for x, y, r in circles:
        union(img, WHITE, ellipse((x, y, x + r, y + r)))


def hand_rows(tops=(2, 0, 1, 3), palm=6, height=13):
    """Mão aberta em pé (11 px de largura): 4 dedos de 1 px separados por contorno, polegar à esquerda."""
    w = 11
    grid = [['.'] * w for _ in range(height)]
    for col, top in zip((3, 5, 7, 9), tops):
        for r in range(top, palm + 1):
            grid[r][col] = 'o' if r == top else ('l' if r < top + 2 else 's')
            for side in (col - 1, col + 1):
                if grid[r][side] == '.':
                    grid[r][side] = 'o'
    for r in range(palm, height - 2):
        for c in range(2, w):
            edge = c in (2, w - 1) or r == height - 3
            grid[r][c] = 'o' if edge else ('S' if c >= w - 3 or r >= height - 4 else 's')
    for r, (c0, c1) in {palm + 1: (0, 2), palm + 2: (0, 2), palm + 3: (1, 2)}.items():  # polegar
        for c in range(c0, c1 + 1):
            grid[r][c] = 'o' if c == c0 or r == palm + 3 else 's'
        if grid[r - 1][c0] == '.':
            grid[r - 1][c0] = 'o'
    for r in range(height - 2, height):  # pulso
        for c in range(4, w - 1):
            grid[r][c] = 'o' if c in (4, w - 2) else 's'
    return [''.join(row) for row in grid]


HAND_UP_LEFT = hand_rows()
HAND_UP_RIGHT = [row[::-1] for row in HAND_UP_LEFT]


@drawing('backpack')
def backpack():
    img = card(SKY)
    union(img, GREEN, rect((10, 3, 15, 11)))
    pencil(img, 19, 10, 22, 2)
    union(img, SHIRT, rrect((6, 9, 25, 28), 5))
    union(img, NAVY, rrect((10, 18, 21, 26), 2))
    dots(img, YELLOW[0], (15, 19), (16, 19))
    for x in range(7, 25):
        img.putpixel((x, 13), rgba(SHIRT[1]))
    return img


@drawing('board')
def board():
    img = card(SKY)
    union(img, WOOD, rect((3, 6, 28, 25)))
    union(img, BREAD, rect((5, 8, 26, 23)), outline=False)
    for i, colors in enumerate([GREEN, YELLOW, BLUE]):
        x = 6 + i * 7
        union(img, colors, rect((x, 11, x + 5, 18)))
        dots(img, RED[0], (x + 2, 10), (x + 3, 10))
    return img


@drawing('breakfast')
def breakfast():
    img = card(SKY)
    union(img, WOOD, rect((2, 24, 29, 27)))
    sprite(img, 6, 4, ['e.e', '.e.', 'e.e', '.e.'])
    union(img, WHITE, ellipse((12, 13, 17, 20)))
    union(img, SKY, ellipse((13, 15, 15, 18)), outline=False)
    union(img, WHITE, rrect((4, 10, 14, 24), 2))
    union(img, WHITE, rrect((15, 21, 29, 24), 1))
    union(img, BREAD, ellipse((17, 9, 28, 17)), rect((18, 13, 27, 22)))
    union(img, CRUMB, ellipse((19, 11, 26, 16)), rect((20, 14, 25, 20)), outline=False)
    return img


@drawing('cap')
def cap():
    img = card(SKY)
    union(img, BLUE, rrect((16, 18, 29, 22), 2))
    union(img, BLUE, lambda d: d.chord((4, 6, 24, 30), 180, 360, fill=1))
    union(img, WHITE, ellipse((12, 6, 15, 9)))
    for x in range(8, 22, 4):
        img.putpixel((x, 12), rgba(BLUE[1]))
    return img


@drawing('clothes')
def clothes():
    img = card(SKY)
    sprite(img, 14, 1, ['.ee.', 'e..e', '...e', '..e.', '.e..'])
    union(img, GREEN, lambda d: d.polygon([(10, 7), (3, 12), (6, 17), (9, 15), (9, 28), (22, 28), (22, 15), (25, 17), (28, 12), (21, 7), (18, 9), (13, 9)], fill=1))
    union(img, YELLOW, ellipse((14, 15, 17, 18)))
    return img


@drawing('colored-pencils')
def colored_pencils():
    img = card(SKY)
    pencil(img, 8, 28, 8, 4, RED)
    pencil(img, 15, 28, 15, 3, BLUE)
    pencil(img, 22, 28, 22, 5, GREEN)
    return img


@drawing('faucet')
def faucet():
    img = card(SKY)
    union(img, GRAY, rect((4, 7, 9, 12)), rrect((8, 6, 21, 11), 2), rect((17, 10, 21, 14)))
    union(img, RED, rrect((10, 3, 15, 6), 1))
    union(img, WATER, rect((18, 15, 20, 27)))
    drops(img, (14, 22), (23, 25))
    return img


@drawing('gel')
def gel():
    img = card(SKY)
    union(img, GRAY, rect((14, 3, 22, 5)), rect((14, 3, 16, 9)))
    union(img, WHITE, rect((12, 9, 18, 12)))
    union(img, GLASS, rrect((8, 12, 22, 28), 3))
    union(img, WATER, rect((10, 18, 20, 26)), outline=False)
    union(img, WHITE, rect((11, 15, 19, 20)))
    sprite(img, 14, 16, ['.b.', 'bbb', '.b.'])
    return img


@drawing('homework')
def homework():
    img = card(SKY)
    noa(img, 9, 3)
    union(img, WOOD, rect((2, 22, 29, 26)))
    union(img, WHITE, lambda d: d.polygon([(4, 22), (6, 15), (15, 15), (15, 22)], fill=1), lambda d: d.polygon([(16, 22), (16, 15), (25, 15), (27, 22)], fill=1))
    sprite(img, 7, 17, ['bbbbbb...bbbbbb', '...............', 'bbbbb....bbbbb.'])
    pencil(img, 27, 8, 22, 18)
    return img


@drawing('hurry')
def hurry():
    img = card(SKY)
    sprite(img, 1, 12, ['PPPP..', '......', '.PPPPP', '......', 'PPP...'])
    union(img, NAVY, rect((10, 26, 13, 30)), rect((17, 26, 20, 30)))
    noa_body(img, 9, 15, 13, 7)
    noa_head(img, 10, 4, face='open')
    arm(img, 21, 18, 26, 14)
    return img


@drawing('materials')
def materials():
    img = card(SKY)
    union(img, PURPLE, rrect((3, 22, 21, 27), 1))
    union(img, SHIRT, rrect((5, 16, 22, 21), 1))
    union(img, GREEN, rrect((3, 10, 20, 15), 1))
    for y, x0, x1 in ((24, 5, 19), (18, 7, 20), (12, 5, 18)):
        for x in range(x0, x1):
            img.putpixel((x, y), rgba(WHITE[0]))
    pencil(img, 22, 27, 27, 6, YELLOW)
    return img


@drawing('notebook')
def notebook():
    img = card(SKY)
    union(img, PURPLE, rrect((6, 5, 26, 28), 2))
    union(img, WHITE, rect((9, 7, 24, 26)))
    for y in range(7, 27, 3):
        dots(img, GRAY[1], (6, y), (7, y))
    union(img, YELLOW, ellipse((12, 10, 18, 16)))
    sprite(img, 11, 19, ['..g...g...g.', '.ggg.ggg.ggg', 'gggggggggggg'])
    return img


@drawing('pencil')
def pencil_card():
    img = card(SKY)
    pencil(img, 7, 26, 25, 5, YELLOW, width=6)
    return img


@drawing('pencil-case')
def pencil_case():
    img = card(SKY)
    pencil(img, 10, 14, 13, 3, RED)
    pencil(img, 17, 14, 20, 4, BLUE)
    union(img, CORAL, rrect((4, 12, 27, 26), 5))
    for x in range(6, 26):
        img.putpixel((x, 15), rgba(CORAL[1]))
    union(img, YELLOW, rrect((20, 14, 23, 18), 1))
    return img


@drawing('pillow')
def pillow():
    img = card(SKY)
    union(img, WHITE, lambda d: d.polygon([(3, 8), (16, 10), (28, 8), (27, 16), (28, 24), (16, 22), (3, 24), (4, 16)], fill=1))
    union(img, GLASS, rrect((8, 12, 23, 20), 3), outline=False)
    sprite(img, 5, 10, ['e.', '.e'])
    sprite(img, 25, 10, ['.e', 'e.'])
    sprite(img, 5, 21, ['.e', 'e.'])
    sprite(img, 25, 21, ['e.', '.e'])
    return img


@drawing('rinse')
def rinse():
    img = card(SKY)
    union(img, GRAY, rrect((9, 2, 21, 6), 2), rect((16, 5, 19, 8)))
    union(img, WATER, rect((16, 9, 18, 15)))
    sprite(img, 4, 13, HAND_UP_LEFT)
    sprite(img, 17, 13, HAND_UP_RIGHT)
    drops(img, (14, 18), (15, 26))
    return img


@drawing('school')
def school():
    img = card(SKY)
    union(img, CORAL, rect((13, 3, 18, 8)))
    dots(img, YELLOW[0], (15, 5), (16, 5))
    union(img, CORAL, lambda d: d.polygon([(2, 15), (15, 7), (16, 7), (29, 15)], fill=1))
    union(img, YELLOW, rect((4, 15, 27, 27)))
    union(img, NAVY, rect((13, 19, 18, 27)))
    union(img, GLASS, rect((6, 18, 10, 22)), rect((21, 18, 25, 22)))
    union(img, WHITE, ellipse((13, 10, 18, 14)))
    return img


@drawing('shower')
def shower():
    img = card(SKY)
    union(img, GRAY, rect((3, 3, 5, 29)), rect((3, 3, 16, 5)), rect((14, 3, 16, 7)))
    union(img, GRAY, rrect((11, 7, 21, 9), 1))
    sprite(img, 12, 11, ['b..b..b', '.......', 'b..b..b'])
    noa_body(img, 10, 24, 14, 6, SKIN)
    noa_head(img, 11, 15, face='closed')
    bubbles(img, (11, 13, 3), (15, 12, 4), (20, 14, 3))
    return img


@drawing('sneakers')
def sneakers():
    img = card(SKY)
    union(img, BLUE, lambda d: d.polygon([(4, 10), (13, 10), (15, 16), (27, 19), (28, 23), (4, 23)], fill=1))
    union(img, WHITE, rect((3, 22, 28, 26)))
    sprite(img, 8, 13, ['w.w', '...', 'w.w', '...', 'w.w'])
    return img


@drawing('soap')
def soap():
    img = card(SKY)
    union(img, PURPLE, rrect((5, 14, 24, 26), 4))
    union(img, PURPLE, rrect((8, 16, 21, 20), 2), outline=False)
    bubbles(img, (18, 5, 5), (24, 10, 3), (11, 8, 4), (25, 18, 3))
    return img


@drawing('tidy')
def tidy():
    img = card(SKY)
    union(img, WOOD, ellipse((3, 4, 7, 8)), ellipse((11, 4, 15, 8)), ellipse((4, 6, 14, 15)))
    sprite(img, 6, 9, ['k..k', '.DD.'])
    union(img, SHIRT, rect((17, 9, 22, 14)))
    union(img, CORAL, rect((22, 5, 27, 10)))
    union(img, PURPLE, rect((3, 16, 28, 28)))
    union(img, PURPLE, rect((2, 15, 29, 18)))
    for x in range(13, 19):
        img.putpixel((x, 22), rgba(INKS['P']))
    return img


@drawing('toothbrush')
def toothbrush():
    img = card(SKY)
    union(img, CORAL, lambda d: d.line([(5, 26), (21, 10)], fill=1, width=4))
    union(img, WHITE, lambda d: d.polygon([(18, 8), (23, 3), (29, 9), (24, 14)], fill=1))
    sprite(img, 21, 6, ['..b', '.b.', 'b.b', '.b.'])
    union(img, WATER, ellipse((20, 1, 26, 6)))
    return img


@drawing('towel')
def towel():
    img = card(SKY)
    union(img, WOOD, rect((4, 5, 27, 7)))
    union(img, GREEN, rect((8, 7, 23, 27)))
    for x in range(9, 23):
        dots(img, WHITE[0], (x, 22), (x, 24))
    return img


@drawing('videogame')
def videogame():
    img = card(SKY)
    union(img, GRAY, rrect((3, 10, 28, 22), 5), ellipse((3, 14, 12, 26)), ellipse((19, 14, 28, 26)))
    sprite(img, 7, 13, ['.kk.', 'kkkk', 'kkkk', '.kk.'])
    dots(img, RED[0], (21, 14), (22, 14), (21, 15), (22, 15))
    dots(img, BLUE[0], (24, 16), (25, 16), (24, 17), (25, 17))
    return img


@drawing('wake-up')
def wake_up():
    img = card(SKY)
    union(img, GLASS, rect((18, 3, 28, 12)))
    union(img, YELLOW, ellipse((21, 7, 26, 12)))
    union(img, WOOD, rect((2, 14, 4, 28)))
    noa(img, 6, 9, face='open')
    arm(img, 6, 21, 3, 13)
    arm(img, 18, 21, 21, 15)
    union(img, BLUE, rrect((3, 22, 29, 28), 2))
    return img


@drawing('wash')
def wash():
    img = card(SKY)
    noa_head(img, 10, 3, face='closed')
    drops(img, (8, 5), (22, 4), (15, 15))
    arm(img, 6, 18, 9, 12)
    arm(img, 24, 18, 21, 12)
    sink(img, 20)
    return img


@drawing('wash-hands')
def wash_hands():
    img = card(SKY)
    sprite(img, 4, 13, HAND_UP_LEFT)
    sprite(img, 17, 13, HAND_UP_RIGHT)
    bubbles(img, (7, 6, 4), (13, 3, 5), (20, 6, 4), (14, 12, 3), (3, 12, 3), (25, 13, 3))
    return img


@drawing('water-bottle')
def water_bottle():
    img = card(SKY)
    union(img, BLUE, rect((12, 2, 19, 6)))
    union(img, GLASS, rrect((9, 6, 22, 29), 3))
    union(img, WATER, rect((10, 13, 21, 28)), outline=False)
    union(img, BLUE, rect((9, 17, 22, 21)))
    dots(img, (255, 255, 255), (11, 9), (11, 10), (11, 11))
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    images = {name: fn() for name, fn in CARDS.items()}
    for name, img in images.items():
        img.save(OUT / f'{name}.png')
    print(f'{len(images)} cartões em {OUT}')
    if len(sys.argv) > 1:  # prévia: todos ampliados 4×, 8 por linha
        cols, scale = 8, 4
        rows = (len(images) + cols - 1) // cols
        sheet = Image.new('RGBA', (cols * (S * scale + 8), rows * (S * scale + 8)), (255, 250, 240, 255))
        for i, img in enumerate(images.values()):
            sheet.alpha_composite(img.resize((S * scale, S * scale), Image.NEAREST), ((i % cols) * (S * scale + 8), (i // cols) * (S * scale + 8)))
        sheet.save(sys.argv[1])


if __name__ == '__main__':
    main()
