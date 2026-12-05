"""Bloco "comida" no formato 48×40 (substitui 7 cartões de 32×32).

A comida aparece de perto, na mesa da cozinha; o Noa entra em "tomar café"
e em "mostrar o pote" (pedir ajuda para abrir).
Mesmos nomes de assets/images/cards/. Saem em design/assets/cards-48/; build_cards48.py publica no app.

Uso, na pasta do projeto:  python tools/art/draw_food48.py
"""
from cardkit48 import (
    W, H, SKIN, RED, LEAF, BLUE, WOOD, WHITE, GLASS, WATER, OUTLINE, rgba,
    shape, ellipse, rect, rrect, put,
)
from scenes48 import scene, ground_shadow
from deck48 import Deck
from props48 import desk_closeup, DESK
from poses48 import figure
from pixkit import mask_of, paint

BREAD = ((226, 168, 96), (196, 136, 72), (240, 196, 132))
CRUMB = ((250, 228, 180), (236, 206, 150), (255, 242, 210))
BANANA = ((246, 210, 96), (222, 176, 66), (252, 232, 150))
PLATE = ((250, 250, 246), (222, 226, 228), (255, 255, 255))
MILK = ((250, 248, 240), (226, 222, 210), (255, 255, 255))
COOKIE = ((214, 160, 100), (186, 130, 76), (232, 188, 132))
BOX = ((244, 194, 91), (214, 160, 60), (252, 222, 140))
LUNCHBOX = ((156, 204, 138), (112, 168, 104), (196, 228, 176))
DECK = Deck()



def plate(img, cx, y, w=30):
    """Prato branco visto de lado, em cima da mesa."""
    ground_shadow(img, cx, y + 4, w)
    shape(img, PLATE, ellipse((cx - w // 2, y - 3, cx + w // 2, y + 3)))


def apple(img, cx, cy, r=8):
    """Maçã vermelha com cabinho, folha e brilho."""
    shape(img, RED, ellipse((cx - r, cy - r + 1, cx + r, cy + r)))
    put(img, OUTLINE, (cx - 1, cy - r + 2), (cx, cy - r + 2))  # covinha do cabinho
    shape(img, WOOD, rect((cx - 1, cy - r - 3, cx, cy - r + 2)))
    shape(img, LEAF, ellipse((cx + 1, cy - r - 4, cx + 6, cy - r)))
    put(img, (255, 255, 255), (cx - r + 3, cy - r + 4), (cx - r + 3, cy - r + 5))


def crescent(img, colors, outer, inner):
    """Forma de lua (a banana): elipse de fora menos a elipse de dentro."""
    cells = mask_of(W, H, ellipse(outer)) - mask_of(W, H, ellipse(inner))
    paint(img, cells, colors)


@DECK.card('apple')
def apple_card():
    """Maçã: uma maçã grande no prato."""
    img = desk_closeup('cozinha')
    plate(img, 24, 31)
    apple(img, 24, 21, 9)
    return img


@DECK.card('banana')
def banana():
    """Banana: uma banana madura no prato, com a pontinha escura."""
    img = desk_closeup('cozinha')
    plate(img, 24, 31)
    crescent(img, BANANA, (8, -2, 40, 31), (5, -16, 43, 23))
    put(img, (110, 84, 60), (10, 16), (11, 17), (37, 16), (38, 15))
    return img


@DECK.card('bread')
def bread():
    """Pão: um pão de forma na tábua, com uma fatia cortada."""
    img = desk_closeup('cozinha')
    ground_shadow(img, 24, 35, 40)
    shape(img, WOOD, rrect((4, 30, 44, 34), 1))  # tábua
    shape(img, BREAD, rrect((6, 14, 30, 30), 5))  # pão inteiro
    for x in (12, 18, 24):
        put(img, BREAD[1], (x, 17), (x + 1, 18), (x + 2, 19))  # cortes na casca
    shape(img, BREAD, rrect((31, 15, 42, 30), 4))  # fatia em pé
    shape(img, CRUMB, rrect((33, 17, 40, 28), 3), outline=False)
    return img


@DECK.card('breakfast')
def breakfast():
    """Tomar café: Noa à mesa com a caneca de leite e o pão."""
    img = scene('cozinha')
    figure(img, 17, 9, 'happy')
    shape(img, DESK, rect((2, 26, 46, 30)))  # mesa na frente
    shape(img, WOOD, rect((5, 30, 8, 39)), rect((40, 30, 43, 39)))
    shape(img, BLUE, rrect((8, 17, 16, 26), 2), rect((16, 19, 18, 23)))  # caneca
    shape(img, MILK, rect((9, 18, 15, 19)), outline=False)
    put(img, (220, 220, 220), (11, 13), (12, 12), (12, 14), (13, 13))  # vapor
    shape(img, PLATE, ellipse((30, 23, 44, 27)))
    shape(img, BREAD, rrect((32, 18, 41, 25), 3))
    shape(img, CRUMB, rrect((34, 20, 39, 24), 2), outline=False)
    return img


@DECK.card('snack')
def snack():
    """Lanche: a lancheira aberta com sanduíche, maçã e suco."""
    img = desk_closeup('cozinha')
    ground_shadow(img, 22, 37, 38)
    shape(img, LUNCHBOX, rrect((3, 22, 40, 36), 3))
    shape(img, ((120, 178, 110), (96, 150, 92), (150, 200, 140)), rect((6, 25, 37, 33)), outline=False)
    shape(img, BREAD, rrect((7, 18, 22, 22), 2), rrect((7, 25, 22, 29), 2))  # sanduíche
    shape(img, LEAF, rect((6, 22, 23, 23)))
    shape(img, ((236, 140, 120), (204, 108, 92), (246, 176, 156)), rect((7, 24, 22, 24)), outline=False)
    apple(img, 30, 24, 5)
    shape(img, BOX, rect((38, 12, 45, 30)))  # caixinha de suco
    shape(img, ((236, 140, 120), (204, 108, 92), (246, 176, 156)), ellipse((39, 18, 44, 24)), outline=False)
    shape(img, WHITE, rect((43, 6, 43, 12)), outline=False)
    put(img, OUTLINE, (42, 6), (44, 6), (42, 7), (44, 7), (42, 8), (44, 8))  # canudo
    return img


@DECK.card('jar')
def jar():
    """Mostrar o pote: Noa mostra o pote de biscoitos fechado (precisa de ajuda para abrir)."""
    img = scene('cozinha')
    ground_shadow(img, 24, 38, 14)
    x, y = 17, 13
    figure(img, x, y, 'holding')
    shape(img, RED, rrect((x + 1, y + 12, x + 12, y + 14), 1))  # tampa, abaixo do queixo
    shape(img, GLASS, rrect((x + 2, y + 14, x + 11, y + 24), 2))  # vidro
    for cx, cy in ((x + 5, y + 20), (x + 8, y + 17), (x + 8, y + 22)):
        shape(img, COOKIE, ellipse((cx - 2, cy - 2, cx + 2, cy + 2)))
    for hx in (x, x + 10):
        shape(img, SKIN, rrect((hx, y + 17, hx + 3, y + 21), 1))
    return img


@DECK.card('water-bottle')
def water_bottle():
    """Garrafa de água: a garrafa cheia na mesa, de perto."""
    img = desk_closeup('cozinha')
    ground_shadow(img, 24, 36, 18)
    shape(img, BLUE, rrect((20, 2, 28, 8), 1))  # tampa
    shape(img, GLASS, rrect((16, 7, 32, 35), 4))
    shape(img, WATER, rect((17, 15, 31, 34)), outline=False)
    shape(img, BLUE, rect((16, 20, 32, 25)))  # rótulo
    img.paste(rgba(WATER[2]), (18, 16, 20, 19))
    put(img, (255, 255, 255), (18, 10), (18, 11), (18, 12), (18, 27), (18, 28), (18, 29))
    return img


def main():
    DECK.write('cartões do bloco comida')


if __name__ == '__main__':
    main()
