"""Bloco "escola e materiais" no formato 48×40 (substitui 10 cartões de 32×32).

Objetos (lápis, lápis de cor, estojo, caderno) aparecem de perto, em cima da mesa;
ações (mochila, quadro da rotina, tarefa, ir à escola, levantar a mão) mostram o Noa.
Mesmos nomes de assets/images/cards/. Saem em design/assets/cards-48/; build_cards48.py publica no app.

Uso, na pasta do projeto:  python tools/art/draw_school48.py
"""
from cardkit48 import (
    SKIN, CORAL, RED, BLUE, YELLOW, GREEN, PURPLE, WOOD, WHITE, GRAY, rgba,
    shape, ellipse, rect, rrect, put,
)
from scenes48 import scene, ground_shadow
from deck48 import Deck
from props48 import DESK, PAPER, BAG, PINK, desk_closeup, table, pencil, book, backpack
from poses48 import figure, palm
from profile48 import side_figure

CHALK = ((120, 160, 132), (96, 136, 110), (146, 184, 154))
ROOF = ((204, 120, 98), (174, 94, 82), (228, 156, 128))
DECK = Deck()



@DECK.card('backpack')
def backpack_card():
    """Preparar a mochila para amanhã: Noa põe o caderno na mochila aberta."""
    img = scene('casa')
    ground_shadow(img, 9, 38, 14)
    ground_shadow(img, 36, 37, 14)
    backpack(img, 30, 23, open_top=True)
    hx, hy = side_figure(img, 2, 13, 'give')
    book(img, hx + 2, hy - 5, GREEN)
    return img


@DECK.card('board')
def board():
    """Olhar o quadro da rotina: os cartões do dia na parede; Noa olha e aponta."""
    img = scene('casa')
    shape(img, WOOD, rect((22, 3, 46, 24)))
    shape(img, ((236, 214, 170), (222, 196, 150), (246, 228, 194)), rect((24, 5, 44, 22)), outline=False)
    for i, (colors, mark) in enumerate(((YELLOW, 'sun'), (BAG, 'brush'), (ROOF, 'house'))):
        cx = 25 + i * 7
        shape(img, PAPER, rect((cx, 8, cx + 5, 17)))
        shape(img, colors, ellipse((cx + 1, 10, cx + 4, 13)) if mark == 'sun' else rect((cx + 1, 10, cx + 4, 13)))
        put(img, (52, 40, 56), (cx + 2, 15), (cx + 3, 15))
    put(img, GREEN[1], (27, 19), (28, 20), (29, 18))  # o primeiro já foi feito
    ground_shadow(img, 9, 38, 14)
    side_figure(img, 2, 13, 'point')
    return img


@DECK.card('homework')
def homework():
    """Fazer a tarefa da escola: Noa escreve no caderno, na mesa."""
    img = scene('casa')
    x, y = 17, 9
    figure(img, x, y, 'thinking')
    shape(img, DESK, rect((4, 26, 44, 30)))  # tampo da mesa na frente
    shape(img, WOOD, rect((7, 30, 10, 39)), rect((38, 30, 41, 39)))
    shape(img, PAPER, rect((14, 22, 34, 27)))  # caderno aberto
    img.paste(rgba(PAPER[1]), (24, 22, 25, 27))
    for yy in (24, 26):
        img.paste(rgba((170, 190, 214)), (16, yy, 22, yy + 1))
    shape(img, SKIN, rrect((27, 21, 30, 24), 1))
    pencil(img, 28, 15, 7, YELLOW, vertical=True)
    return img


@DECK.card('pencil')
def pencil_card():
    """Lápis: um lápis amarelo grande, deitado na mesa."""
    img = desk_closeup()
    ground_shadow(img, 24, 31, 34)
    pencil(img, 4, 24, 34)
    return img


@DECK.card('colored-pencils')
def colored_pencils():
    """Lápis de cor: quatro lápis em pé num pote, em cima da mesa."""
    img = desk_closeup()
    for i, colors in enumerate((RED, BLUE, GREEN, YELLOW)):
        pencil(img, 14 + i * 5, 2 + (i % 2) * 3, 22, colors, vertical=True)
    ground_shadow(img, 24, 35, 22)
    shape(img, ((196, 220, 230), (170, 200, 214), (220, 236, 242)), rrect((12, 18, 35, 34), 2))  # pote
    return img


@DECK.card('pencil-case')
def pencil_case():
    """Estojo: o estojo aberto, com lápis e borracha dentro."""
    img = desk_closeup()
    ground_shadow(img, 24, 36, 38)
    shape(img, CORAL, rrect((4, 18, 44, 34), 4))
    shape(img, ((150, 70, 66), (120, 56, 54), (170, 90, 86)), rrect((7, 21, 41, 31), 2), outline=False)  # o forro
    pencil(img, 9, 22, 22, BLUE)
    pencil(img, 13, 26, 18, GREEN)
    shape(img, WHITE, rect((35, 23, 39, 28)))  # borracha
    put(img, GRAY[0], *[(x, 18) for x in range(8, 41, 2)])  # zíper
    return img


@DECK.card('notebook')
def notebook():
    """Caderno de desenho: aberto na mesa, com um sol e uma flor desenhados."""
    img = desk_closeup()
    ground_shadow(img, 24, 37, 40)
    shape(img, PAPER, rect((3, 9, 23, 35)), rect((24, 9, 44, 35)))
    for y in range(11, 35, 3):  # espiral
        put(img, GRAY[1], (23, y), (24, y))
    shape(img, YELLOW, ellipse((7, 13, 14, 20)))
    shape(img, GREEN, rect((30, 24, 31, 32)), outline=False)
    shape(img, PINK, ellipse((27, 18, 34, 25)))
    put(img, YELLOW[0], (30, 21), (31, 21))
    img.paste(rgba(GREEN[0]), (5, 31, 22, 33))
    return img


@DECK.card('materials')
def materials():
    """Organizar os materiais: Noa empilha os livros na estante, em ordem."""
    img = scene('escola')
    table(img, 26, 46, 24)
    for i, colors in enumerate((RED, BAG, GREEN)):
        book(img, 29, 19 - i * 5, colors, w=12)
    shape(img, ((196, 220, 230), (170, 200, 214), (220, 236, 242)), rrect((42, 16, 46, 24), 1))
    pencil(img, 43, 9, 8, YELLOW, vertical=True)
    ground_shadow(img, 9, 38, 14)
    hx, hy = side_figure(img, 2, 13, 'give')
    book(img, hx - 2, hy - 5, PURPLE, w=10)
    return img


@DECK.card('school')
def school():
    """Ir à escola: Noa de mochila nas costas, a caminho da escola."""
    img = scene('bairro')
    shape(img, ((244, 214, 140), (220, 182, 100), (252, 234, 180)), rect((22, 10, 46, 30)))  # prédio
    shape(img, ROOF, lambda d: d.polygon([(19, 11), (34, 1), (49, 11)], fill=1))
    shape(img, BAG, rect((31, 20, 37, 30)))  # porta
    for wx in (25, 40):
        shape(img, PAPER, rect((wx, 14, wx + 4, 18)))
    shape(img, YELLOW, ellipse((32, 5, 36, 9)))  # sino
    ground_shadow(img, 11, 38, 14)
    shape(img, BAG, rrect((1, 23, 8, 33), 2))  # mochila nas costas (atrás do corpo)
    side_figure(img, 4, 13, 'run', face='smile')
    return img


@DECK.card('raise-hand')
def raise_hand():
    """Levantar a mão: na sala de aula, Noa levanta a mão para falar."""
    img = scene('escola')
    shape(img, CHALK, rect((2, 3, 22, 17)))  # lousa
    shape(img, WOOD, rect((1, 2, 23, 3)), rect((1, 17, 23, 18)))
    for yy, x1 in ((7, 14), (10, 18), (13, 11)):
        img.paste(rgba(WHITE[2]), (5, yy, x1, yy + 1))
    x, y = 21, 11
    figure(img, x, y, 'raising')
    palm(img, x + 17, y - 4, SKIN, big=True)
    shape(img, DESK, rect((14, 28, 46, 32)))  # carteira
    shape(img, WOOD, rect((17, 32, 19, 39)), rect((41, 32, 43, 39)))
    return img


def main():
    DECK.write('cartões do bloco escola')


if __name__ == '__main__':
    main()
