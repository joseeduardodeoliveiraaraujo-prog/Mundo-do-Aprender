"""Cartões de emoção de exemplo (48×40) e folhas de referência das expressões.

Um cartão por emoção do módulo de emoções (felicidade, tristeza, raiva, medo,
surpresa, calma). Cada um mostra a emoção no rosto e no corpo (poses48.py) e a
causa na cena (sorvete que caiu, torre que desmoronou, chuva forte...).
Saem em design/assets/cards-48/emotion-<id>.png (1×, 2× e 3×); ainda não usados pelo app.

Uso, na pasta do projeto:  python tools/art/draw_emotions48.py
"""
from cardkit48 import (
    Image, shape, ellipse, rect, rrect, YELLOW, RED, BLUE, GREEN, PURPLE, WOOD, WATER,
    head, put, FACES,
)
from scenes48 import scene, ground_shadow
from poses48 import figure
from deck48 import Deck, save
from cast48 import CAIO_HAIR, CAIO_SKIN

DECK = Deck('emotion-')
# Emoções da folha de referência (as poses dos pedidos ficam nos próprios cartões)
SHEET_EMOTIONS = ('happy', 'excited', 'calm', 'sad', 'worried', 'surprised', 'tired', 'thinking', 'angry', 'scared')
CONE = ((226, 168, 96), (196, 136, 72), (240, 196, 132))
PINK = ((232, 176, 196), (204, 140, 168), (248, 214, 226))
STORM = ((120, 132, 164), (100, 110, 142), (146, 158, 188))
FLOWERS = ((232, 176, 196), (244, 194, 91), (255, 255, 255))



@DECK.card('happiness')
def happiness():
    """Feliz: dia de sol no bairro, Noa com os braços para o alto."""
    img = scene('bairro')
    shape(img, YELLOW, ellipse((37, 3, 44, 10)))
    ground_shadow(img, 24, 38, 14)
    figure(img, 17, 13, 'excited')
    return img


@DECK.card('sadness')
def sadness():
    """Triste: o sorvete caiu no chão."""
    img = scene('bairro')
    ground_shadow(img, 17, 38, 14)
    figure(img, 10, 13, 'sad')
    shape(img, PINK, ellipse((30, 33, 39, 37)))  # bola do sorvete no chão
    shape(img, CONE, lambda d: d.polygon([(37, 31), (37, 35), (45, 33)], fill=1))
    put(img, CONE[1], (39, 33), (41, 33))
    return img


@DECK.card('anger')
def anger():
    """Com raiva: a torre de blocos caiu."""
    img = scene('escola')
    ground_shadow(img, 17, 38, 14)
    figure(img, 10, 13, 'angry')
    for colors, box in ((RED, (31, 32, 35, 36)), (BLUE, (37, 30, 41, 34)), (YELLOW, (40, 34, 44, 38)), (GREEN, (34, 35, 38, 38))):
        shape(img, colors, rect(box))
    return img


@DECK.card('fear')
def fear():
    """Com medo: tempestade lá fora, pela janela."""
    img = scene('casa')
    shape(img, ((92, 108, 160), (72, 86, 136), (120, 136, 186)), rect((30, 4, 44, 16)))
    shape(img, STORM, ellipse((31, 5, 39, 10)), ellipse((35, 4, 43, 10)))  # nuvem
    for x in (33, 37, 41):  # chuva
        put(img, WATER[0], (x, 12), (x - 1, 14))
    shape(img, WOOD, rect((29, 3, 45, 4)), rect((29, 16, 45, 17)), rect((29, 3, 30, 17)), rect((44, 3, 45, 17)))
    ground_shadow(img, 15, 38, 14)
    figure(img, 8, 13, 'scared')
    return img


@DECK.card('surprise')
def surprise():
    """Surpreso: um presente apareceu."""
    img = scene('casa')
    ground_shadow(img, 15, 38, 14)
    figure(img, 8, 13, 'surprised')
    ground_shadow(img, 38, 37, 12)
    shape(img, PURPLE, rect((33, 27, 43, 36)))
    shape(img, PURPLE, rect((32, 24, 44, 27)))  # tampa
    shape(img, YELLOW, rect((37, 24, 39, 36)), outline=False)
    shape(img, YELLOW, ellipse((33, 19, 37, 24)), ellipse((39, 19, 43, 24)))  # laço
    return img


@DECK.card('calm')
def calm():
    """Calmo: Noa tranquilo perto do canteiro de flores."""
    img = scene('bairro')
    shape(img, ((156, 196, 150), (132, 176, 134), (182, 214, 172)), rrect((31, 27, 46, 36), 3))
    for i, (x, y) in enumerate(((34, 29), (38, 28), (42, 30), (36, 32), (40, 33))):
        put(img, FLOWERS[i % 3], (x, y), (x + 1, y))
        put(img, YELLOW[1], (x, y + 1))
    ground_shadow(img, 17, 38, 14)
    figure(img, 10, 13, 'calm')
    return img


def expressions_sheet():
    """Folha com todas as expressões (Noa em cima, Caio embaixo)."""
    cell = 20
    sheet = Image.new('RGBA', (cell * len(FACES), cell * 2), (255, 250, 240, 255))
    for i, face in enumerate(FACES):
        head(sheet, i * cell + 3, 4, face=face)
        head(sheet, i * cell + 3, cell + 4, skin=CAIO_SKIN, hair=CAIO_HAIR, face=face, style='short')
    return sheet


def body_cues_sheet():
    """Folha com as emoções de corpo inteiro (rosto + pose)."""
    cell_w, cell_h = 28, 34
    sheet = Image.new('RGBA', (cell_w * len(SHEET_EMOTIONS), cell_h), (255, 250, 240, 255))
    for i, emotion in enumerate(SHEET_EMOTIONS):
        figure(sheet, i * cell_w + 7, 7, emotion)
    return sheet


def main():
    DECK.write('cartões de emoção')
    save(expressions_sheet(), 'expressions', (1, 4))
    save(body_cues_sheet(), 'body-cues', (1, 4))
    print(f'Folhas: {len(FACES)} expressões e {len(SHEET_EMOTIONS)} poses')


if __name__ == '__main__':
    main()
