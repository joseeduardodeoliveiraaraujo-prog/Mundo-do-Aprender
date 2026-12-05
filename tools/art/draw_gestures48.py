"""Cartões de gesto de exemplo (48×40), com as pessoas de perfil (profile48.py).

De lado, a direção do gesto fica clara: o braço aponta ou entrega para alguém.
Saem em design/assets/cards-48/<nome>.png (1×, 2× e 3×), junto com uma folha
de referência das poses de perfil. Ainda fora do app.

Uso, na pasta do projeto:  python tools/art/draw_gestures48.py
"""
from cardkit48 import (
    Image, shape, rect, rrect, BLUE, GLASS, WATER, put,
)
from scenes48 import scene, ground_shadow, beach_ball
from deck48 import Deck, save
from cast48 import CAIO_HAIR, CAIO_SKIN, CAIO_SHIRT
from props48 import table
from profile48 import side_figure

DECK = Deck()



def bottle(img, x, top):
    """Garrafa de água com tampa azul e rótulo (canto esquerdo em x, tampa em top)."""
    shape(img, BLUE, rect((x + 2, top, x + 5, top + 3)))
    shape(img, GLASS, rrect((x, top + 3, x + 7, top + 15), 2))
    shape(img, WATER, rect((x + 1, top + 7, x + 6, top + 14)), outline=False)
    shape(img, BLUE, rect((x, top + 9, x + 7, top + 11)))
    put(img, (255, 255, 255), (x + 1, top + 5), (x + 1, top + 6))


@DECK.card('point')
def point():
    """Apontar para a garrafa: Noa, de lado, aponta a garrafa na mesa."""
    img = scene('casa')
    table(img, 32, 46, 23)
    bottle(img, 36, 8)
    ground_shadow(img, 10, 38, 14)
    side_figure(img, 3, 13, 'point')
    return img


@DECK.card('give')
def give():
    """Dar a bola: Noa entrega a bola ao Caio, que estende a mão."""
    img = scene('bairro')
    ground_shadow(img, 9, 38, 14)
    ground_shadow(img, 39, 38, 14)
    hx, hy = side_figure(img, 2, 13, 'give', face='open')
    side_figure(img, 32, 13, 'give', facing='left', skin=CAIO_SKIN, hair=CAIO_HAIR, shirt=CAIO_SHIRT)
    beach_ball(img, hx + 1, hy - 3, 3)
    return img


def profile_sheet():
    """Folha com os gestos de perfil, virados para a direita e para a esquerda."""
    cell_w, cell_h, gestures = 32, 34, ('down', 'point', 'give')
    sheet = Image.new('RGBA', (cell_w * len(gestures) * 2, cell_h), (255, 250, 240, 255))
    for i, (facing, gesture) in enumerate((f, g) for f in ('right', 'left') for g in gestures):
        x = i * cell_w + (4 if facing == 'right' else 14)
        side_figure(sheet, x, 7, gesture, facing=facing)
    return sheet


def main():
    DECK.write('cartões de gesto')
    save(profile_sheet(), 'profile', (1, 4))


if __name__ == '__main__':
    main()
