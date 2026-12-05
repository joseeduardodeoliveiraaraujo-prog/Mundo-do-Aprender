"""Bloco "brincar e casa" no formato 48×40 (substitui 7 cartões de 32×32).

Brinquedos de perto (quebra-cabeça, controle, carro, travesseiro) e o Noa em
"brincar", "arrumar o quarto" e "acordar".
Mesmos nomes de assets/images/cards/. Saem em design/assets/cards-48/; build_cards48.py publica no app.

Uso, na pasta do projeto:  python tools/art/draw_play48.py
"""
from cardkit48 import (
    W, H, CORAL, RED, YELLOW, GREEN, BLUE, PURPLE, WOOD, WHITE, GLASS, GRAY, SHIRT, rgba,
    shape, ellipse, rect, rrect, put, person, hand,
)
from scenes48 import scene, ground_shadow, beach_ball
from deck48 import Deck
from props48 import desk_closeup, MINT
from poses48 import figure, limb
from profile48 import side_figure

TEDDY = ((184, 136, 96), (156, 110, 78), (206, 164, 120))
MUZZLE = ((236, 206, 160), (214, 180, 130), (248, 226, 190))
PAD = ((206, 210, 222), (172, 178, 196), (230, 232, 240))
DARK = (52, 40, 56)
PILLOW = ((226, 236, 248), (196, 212, 232), (246, 250, 255))
BLANKET = MINT
SKY = ((190, 222, 246), (160, 200, 236), (214, 236, 250))
ROAD = (196, 196, 206)
DECK = Deck()



def teddy(img, cx, base):
    """Ursinho sentado (9×17), com a base em y = base."""
    shape(img, TEDDY, ellipse((cx - 5, base - 17, cx - 2, base - 14)), ellipse((cx + 2, base - 17, cx + 5, base - 14)))
    shape(img, TEDDY, ellipse((cx - 4, base - 8, cx + 4, base)))
    shape(img, TEDDY, ellipse((cx - 4, base - 16, cx + 4, base - 8)))
    shape(img, MUZZLE, ellipse((cx - 2, base - 12, cx + 2, base - 9)), outline=False)
    put(img, DARK, (cx - 2, base - 13), (cx + 2, base - 13), (cx, base - 11))


def window(img, sky):
    """Janela de madeira na parede, à direita."""
    shape(img, sky, rect((30, 4, 44, 16)))
    shape(img, WOOD, rect((29, 3, 45, 4)), rect((29, 16, 45, 17)), rect((29, 3, 30, 17)), rect((44, 3, 45, 17)))


@DECK.card('play')
def play():
    """Brincar: Noa põe o último bloco na torre; o ursinho olha."""
    img = scene('casa')
    ground_shadow(img, 13, 38, 14)
    ground_shadow(img, 30, 38, 12)
    shape(img, BLUE, rect((25, 31, 35, 37)))
    shape(img, YELLOW, rect((27, 25, 33, 31)))
    teddy(img, 41, 37)
    x, y = 6, 13
    person(img, x, y, face='open', arms=('down', None))
    limb(img, x + 11, y + 13, x + 17, y + 9, SHIRT)
    shape(img, RED, rect((26, 15, 32, 21)))  # o bloco na mão, em cima da torre
    hand(img, x + 18, y + 8)
    return img


@DECK.card('puzzle')
def puzzle():
    """Quebra-cabeça: três peças no lugar e a última ao lado do encaixe."""
    img = desk_closeup('casa')
    ground_shadow(img, 21, 38, 30)
    shape(img, WOOD, rrect((5, 17, 35, 38), 2))  # bandeja
    img.paste(rgba(WOOD[1]), (8, 20, 33, 36))
    shape(img, BLUE, rect((21, 20, 32, 27)))
    shape(img, YELLOW, rect((8, 29, 19, 36)), ellipse((12, 26, 16, 30)))
    shape(img, GREEN, rect((8, 20, 19, 27)), ellipse((18, 22, 22, 26)))
    ground_shadow(img, 41, 35, 12)
    shape(img, CORAL, rect((37, 24, 46, 32)), ellipse((34, 26, 38, 30)))  # peça que falta
    put(img, (255, 255, 255), (39, 25), (40, 25))
    return img


@DECK.card('videogame')
def videogame():
    """Controle de videogame: o controle em cima da mesa, de perto."""
    img = desk_closeup('casa')
    ground_shadow(img, 24, 37, 36)
    img.paste(rgba(GRAY[1]), (24, 0, 25, 17))  # fio subindo
    shape(img, PAD, rrect((7, 16, 41, 29), 5), ellipse((5, 21, 18, 36)), ellipse((30, 21, 43, 36)))
    img.paste(rgba(DARK), (11, 22, 18, 24))  # direcional em cruz
    img.paste(rgba(DARK), (13, 20, 16, 26))
    for color, (bx, by) in ((RED, (34, 20)), (BLUE, (31, 23)), (GREEN, (37, 23)), (YELLOW, (34, 26))):
        shape(img, color, rect((bx, by, bx + 1, by + 1)), outline=False)
    put(img, PAD[1], (21, 24), (22, 24), (26, 24), (27, 24))  # botões do meio
    put(img, (255, 255, 255), (10, 18), (11, 18), (12, 18))
    return img


@DECK.card('car')
def car():
    """Carro: um carro vermelho parado na rua do bairro."""
    img = scene('bairro')
    img.paste(rgba(ROAD), (0, 31, W, H))
    for x in range(2, W, 10):
        img.paste(rgba(WHITE[0]), (x, 38, x + 5, 39))
    ground_shadow(img, 24, 35, 40)
    shape(img, RED, rrect((14, 11, 34, 24), 4))  # cabine
    shape(img, GLASS, rect((17, 14, 23, 21)), rect((26, 14, 31, 21)))
    shape(img, RED, rrect((3, 20, 45, 32), 3))
    put(img, RED[1], *[(24, y) for y in range(22, 30)])  # porta
    put(img, RED[1], (27, 24), (28, 24))
    shape(img, YELLOW, rect((42, 23, 44, 25)), outline=False)
    for wx in (7, 31):
        shape(img, GRAY, ellipse((wx, 27, wx + 9, 36)))
        shape(img, WHITE, ellipse((wx + 3, 30, wx + 6, 33)))
    return img


@DECK.card('pillow')
def pillow():
    """Travesseiro: o travesseiro fofo em cima da cama, de perto."""
    img = scene('casa')
    shape(img, WOOD, rrect((1, 6, 46, 26), 3))  # cabeceira
    img.paste(rgba(WHITE[0]), (0, 24, W, H))  # lençol
    shape(img, PILLOW, rrect((6, 12, 41, 32), 7))
    shape(img, PILLOW, rrect((10, 16, 37, 28), 5), outline=False)
    put(img, PILLOW[1], *[(x, 22) for x in range(14, 34, 3)])  # costura
    put(img, (255, 255, 255), (11, 15), (12, 15), (13, 15))
    shape(img, BLANKET, rrect((-3, 33, 50, 44), 2))
    img.paste(rgba(BLANKET[2]), (0, 34, W, 35))
    return img


@DECK.card('tidy')
def tidy():
    """Arrumar o quarto: Noa guarda o bloco na caixa de brinquedos."""
    img = scene('casa')
    ground_shadow(img, 15, 38, 14)
    ground_shadow(img, 37, 38, 20)
    teddy(img, 41, 33)
    beach_ball(img, 32, 25, 3)
    shape(img, PURPLE, rect((27, 26, 46, 37)))  # caixa na frente dos brinquedos
    shape(img, PURPLE, rect((26, 25, 47, 27)))
    hx, hy = side_figure(img, 9, 13, 'give', face='smile')
    shape(img, BLUE, rect((hx - 2, hy - 6, hx + 3, hy - 1)))
    put(img, BLUE[2], (hx - 1, hy - 5))
    shape(img, WOOD, rrect((1, 34, 9, 37), 1))  # livro ainda no chão
    return img


@DECK.card('wake-up')
def wake_up():
    """Acordar: o sol na janela; Noa se espreguiça sentado na cama."""
    img = scene('casa')
    window(img, SKY)
    shape(img, YELLOW, ellipse((35, 6, 41, 12)))
    ground_shadow(img, 24, 38, 38)
    shape(img, WOOD, rect((4, 18, 7, 37)), rect((41, 26, 44, 37)))  # cabeceira e pé da cama
    shape(img, WOOD, rect((4, 31, 44, 34)))
    shape(img, WHITE, rrect((6, 20, 20, 28), 2))  # travesseiro
    figure(img, 13, 9, 'stretching')
    shape(img, BLANKET, rrect((8, 26, 42, 32), 2))
    shape(img, ((206, 230, 198), (170, 206, 170), (230, 244, 226)), rect((8, 26, 42, 27)))
    return img


def main():
    DECK.write('cartões do bloco brincar e casa')


if __name__ == '__main__':
    main()
