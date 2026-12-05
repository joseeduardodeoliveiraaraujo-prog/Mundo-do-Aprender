"""Cartões-vinheta de exemplo (48×40): os primeiros cartões do formato novo.

Cada imagem é a cena inteira: lugar da ação ao fundo, pessoas com sombra no chão
e o detalhe que explica a ação. Saem em design/assets/cards-48/ (1×, 2× e 3×);
build_cards48.py publica no app os que o jogo usa.

Uso, na pasta do projeto:  python tools/art/draw_cards48.py [previa.png]
"""
import sys

from cardkit48 import (
    W, H, Image, shape, ellipse, rect, rrect, OUTLINE, YELLOW, WOOD, WHITE, GLASS, WATER, person,
    hand, sleeve, head, sprite, put, open_hand,
)
from scenes48 import scene, ground_shadow, bubble, beach_ball
from deck48 import Deck
from cast48 import CAIO_HAIR, CAIO_SKIN
from props48 import table

DECK = Deck()
NIGHT = ((92, 108, 160), (72, 86, 136), (120, 136, 186))
QUESTION = ['.oo.', 'o..o', '..o.', '.o..', '....', '.o..']




def glass_of_water(img, x, y):
    """Copo 6×8 com água (canto em x, y)."""
    shape(img, GLASS, rect((x, y, x + 5, y + 8)))
    shape(img, WATER, rect((x + 1, y + 3, x + 4, y + 7)), outline=False)
    put(img, (255, 255, 255), (x + 1, y + 1), (x + 1, y + 2))


@DECK.card('ask')
def ask():
    """Posso brincar? Noa pergunta ao Caio, que segura a bola."""
    img = scene('bairro')
    ground_shadow(img, 13, 38, 14)
    ground_shadow(img, 36, 38, 14)
    person(img, 6, 13, face='hopeful', arms=('down', None))
    sleeve(img, 20, 19, 22, 26)
    hand(img, 20, 16)  # mão levantada: pedir a vez
    person(img, 29, 13, skin=CAIO_SKIN, hair=CAIO_HAIR, shirt=((240, 180, 96), (214, 150, 70), (250, 206, 140)),
           arms=(None, None), style='short')
    beach_ball(img, 35, 29, 4)
    hand(img, 29, 28, CAIO_SKIN)
    hand(img, 39, 28, CAIO_SKIN)
    bubble(img, 1, 1, 21, 10)
    beach_ball(img, 7, 5, 2)
    sprite(img, 13, 3, QUESTION)
    return img


@DECK.card('ball')
def ball():
    """Mostrar a bola: Noa segura a bola na frente do corpo."""
    img = scene('bairro')
    ground_shadow(img, 24, 38, 14)
    person(img, 17, 13, face='open', arms=(None, None))
    beach_ball(img, 24, 30, 6)
    hand(img, 16, 28)
    hand(img, 30, 28)
    for x, y, dx in ((14, 19, -1), (33, 19, 1)):  # risquinhos de "olha" dos dois lados da bola
        put(img, YELLOW[1], (x, y), (x + dx, y - 1), (x + dx, y + 3), (x + 2 * dx, y + 3))
    return img


@DECK.card('sleep')
def sleep():
    """Quero dormir: Noa deitado na cama; pela janela, a lua."""
    img = scene('casa')
    shape(img, NIGHT, rect((30, 4, 44, 16)))  # janela com a noite
    shape(img, WOOD, rect((29, 3, 45, 4)), rect((29, 16, 45, 17)), rect((29, 3, 30, 17)), rect((44, 3, 45, 17)), rect((37, 3, 37, 17)))
    shape(img, YELLOW, ellipse((32, 6, 35, 9)))
    put(img, NIGHT[0], (34, 6), (35, 7), (34, 7))
    put(img, (255, 244, 200), (41, 7), (40, 11))
    ground_shadow(img, 24, 38, 38)
    shape(img, WOOD, rect((4, 18, 7, 37)), rect((41, 26, 44, 37)))  # cabeceira e pé da cama
    shape(img, WOOD, rect((4, 31, 44, 34)))
    shape(img, WHITE, rrect((6, 20, 20, 28), 2))  # travesseiro
    head(img, 7, 15, face='closed')
    shape(img, ((170, 206, 170), (128, 170, 140), (206, 230, 198)), rrect((8, 26, 42, 32), 2))  # cobertor
    shape(img, ((206, 230, 198), (170, 206, 170), (230, 244, 226)), rect((8, 26, 42, 27)))
    return img


@DECK.card('water')
def water():
    """Quero água: Noa segura um copo; na mesa, a jarra."""
    img = scene('casa')
    table(img, 30, 46, 23)
    shape(img, GLASS, rrect((36, 12, 43, 23), 2), rect((43, 14, 45, 19)))  # jarra
    shape(img, WATER, rect((37, 16, 42, 22)), outline=False)
    put(img, (255, 255, 255), (37, 14), (37, 15))
    ground_shadow(img, 15, 38, 14)
    person(img, 8, 13, face='open', arms=('down', None))
    sleeve(img, 20, 25, 22, 27)
    glass_of_water(img, 24, 21)
    hand(img, 22, 26)
    return img


@DECK.card('wave')
def wave():
    """Dar oi: Noa acena com a mão aberta."""
    img = scene('bairro')
    ground_shadow(img, 24, 38, 14)
    person(img, 17, 13, arms=('down', None))
    sleeve(img, 31, 19, 33, 26)
    open_hand(img, 30, 12)
    for x, y in ((40, 12), (41, 14), (41, 16)):  # o movimento do aceno
        put(img, OUTLINE, (x, y))
    return img


@DECK.card('cover-ears')
def cover_ears():
    """Tapar os ouvidos: barulho demais na sala; Noa incomodado tapa as orelhas."""
    img = scene('escola')
    ground_shadow(img, 24, 38, 14)
    sleeve(img, 14, 19, 16, 27)  # braços por baixo da cabeça
    sleeve(img, 31, 19, 33, 27)
    person(img, 17, 13, face='worried', arms=(None, None))
    hand(img, 15, 16)  # mãos nas orelhas
    hand(img, 30, 16)
    for x0, step in ((10, -1), (37, 1)):  # ondas do barulho, dos dois lados
        for i, y in enumerate((12, 16, 20)):
            put(img, OUTLINE, (x0 + step * (i % 2), y), (x0 + step * (i % 2), y + 1))
    return img


def main():
    images = DECK.write('cartões de exemplo')
    if len(sys.argv) > 1:  # prévia: ampliados 5×, 3 por linha
        cols, scale, gap = 3, 5, 10
        rows = (len(images) + cols - 1) // cols
        sheet = Image.new('RGBA', (cols * (W * scale + gap), rows * (H * scale + gap)), (255, 250, 240, 255))
        for i, img in enumerate(images.values()):
            pos = ((i % cols) * (W * scale + gap), (i // cols) * (H * scale + gap))
            sheet.alpha_composite(img.resize((W * scale, H * scale), Image.NEAREST), pos)
        sheet.save(sys.argv[1])


if __name__ == '__main__':
    main()
