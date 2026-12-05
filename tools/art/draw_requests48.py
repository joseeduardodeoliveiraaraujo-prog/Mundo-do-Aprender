"""Cartões de pedido de exemplo (48×40): as formas de comunicar o que sente.

As quatro opções do módulo de emoções (`expressions` em js/data/emotions.js):
conversar, pedir ajuda, ficar em silêncio e fazer uma pausa. Saem em
design/assets/cards-48/request-<id>.png (1×, 2× e 3×); ainda não usados pelo app.

Uso, na pasta do projeto:  python tools/art/draw_requests48.py
"""
from cardkit48 import (
    shape, ellipse, rect, rrect, PURPLE, LEAF, WOOD, put,
)
from scenes48 import scene, ground_shadow, bubble
from deck48 import Deck
from cast48 import GABI
from poses48 import figure
from profile48 import side_figure

TOY_BOX = ((126, 166, 224), (96, 132, 196), (164, 194, 238))
POT = ((204, 120, 98), (174, 94, 82), (228, 156, 128))
TEXT_LINE = (156, 164, 180)
DECK = Deck('request-')



@DECK.card('talk')
def talk():
    """Quero conversar: Noa fala com a Gabi, frente a frente."""
    img = scene('conversa')
    ground_shadow(img, 10, 38, 14)
    ground_shadow(img, 38, 38, 14)
    side_figure(img, 3, 13, face='open')
    side_figure(img, 32, 9, facing='left', **GABI)
    bubble(img, 1, 1, 19, 9)
    for y, x1 in ((4, 15), (6, 12)):  # linhas de fala dentro do balão
        img.paste((*TEXT_LINE, 255), (5, y, x1 + 1, y + 1))
    return img


@DECK.card('help')
def help_request():
    """Preciso de ajuda: a caixa está alta demais; a Gabi vem ajudar."""
    img = scene('casa')
    shape(img, WOOD, rect((14, 7, 32, 9)))  # prateleira, alta demais para o Noa
    shape(img, TOY_BOX, rect((18, 0, 28, 7)))
    put(img, (255, 255, 255), (20, 2), (21, 2))
    ground_shadow(img, 12, 38, 14)
    ground_shadow(img, 39, 38, 14)
    figure(img, 5, 13, 'reaching')
    side_figure(img, 33, 9, 'give', facing='left', **GABI)
    return img


@DECK.card('quiet')
def quiet():
    """Quero ficar um pouco em silêncio: olhos fechados, dedo na boca."""
    img = scene('casa')
    shape(img, LEAF, ellipse((36, 14, 42, 22)), ellipse((40, 17, 46, 24)), ellipse((33, 18, 39, 25)))
    shape(img, POT, rrect((35, 24, 44, 31), 1))  # vaso com planta
    ground_shadow(img, 39, 32, 12)
    ground_shadow(img, 20, 38, 14)
    figure(img, 13, 13, 'quiet')
    return img


@DECK.card('pause')
def pause():
    """Preciso de uma pausa: Noa descansa sentado num pufe."""
    img = scene('casa')
    ground_shadow(img, 24, 38, 32)
    shape(img, PURPLE, ellipse((10, 25, 38, 41)))  # encosto do pufe
    figure(img, 17, 13, 'resting')
    shape(img, PURPLE, ellipse((8, 32, 40, 44)))  # frente do pufe, cobre as pernas
    put(img, PURPLE[2], (14, 34), (15, 34), (16, 33))
    return img


def main():
    DECK.write('cartões de pedido')


if __name__ == '__main__':
    main()
