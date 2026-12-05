"""Bloco "comunicação e sentimentos" no formato 48×40 (substitui 14 cartões de 32×32).

Mesmos nomes de assets/images/cards/ (call-adult, hello, hug...). Saem em
design/assets/cards-48/ (1×, 2× e 3×); build_cards48.py publica no app.

Uso, na pasta do projeto:  python tools/art/draw_comm48.py
"""
from cardkit48 import (
    shape, ellipse, rect, rrect, OUTLINE, YELLOW, RED, GRAY,
    WOOD, put, head,
)
from scenes48 import scene, ground_shadow, sound_lines
from deck48 import Deck
from cast48 import CAIO, CAIO_HAIR, CAIO_SKIN, GABI
from props48 import table
from draw_requests48 import pause as request_pause, quiet as request_quiet
from poses48 import figure, limb
from profile48 import side_figure

SAND = ((244, 214, 140), (220, 182, 100), (252, 234, 180))
SOFA = ((134, 184, 140), (104, 152, 114), (170, 210, 170))
DECK = Deck()



@DECK.card('call-adult')
def call_adult():
    """Chamar um adulto: Noa chama com a mão na boca; a Gabi, longe, escuta."""
    img = scene('bairro')
    ground_shadow(img, 9, 38, 14)
    ground_shadow(img, 40, 38, 14)
    side_figure(img, 2, 13, 'call', face='open')
    sound_lines(img, 21, 20)
    side_figure(img, 34, 9, facing='left', **GABI)
    return img


@DECK.card('hello')
def hello():
    """Oi!: Noa e Caio se cumprimentam acenando."""
    img = scene('bairro')
    ground_shadow(img, 15, 38, 14)
    ground_shadow(img, 34, 38, 14)
    figure(img, 8, 13, 'waving-left')  # cada um acena com o braço de fora
    figure(img, 27, 13, 'waving', **CAIO, style='short')
    return img


@DECK.card('hug')
def hug():
    """Um abraço: Noa e Caio abraçados, cabeças encostadas."""
    img = scene('bairro')
    ground_shadow(img, 24, 38, 28)
    figure(img, 23, 13, 'happy', **CAIO, style='short')
    figure(img, 10, 14, 'happy')
    head(img, 23, 13, CAIO_SKIN, CAIO_HAIR, 'closed', style='short')
    head(img, 10, 14, face='closed')
    limb(img, 15, 25, 30, 25, ((140, 201, 218), (100, 168, 190), (180, 224, 236)))  # braço do Noa nas costas do Caio
    shape(img, ((240, 190, 130), (214, 156, 102), (250, 212, 162)), rect((31, 24, 33, 27)))
    shape(img, RED, ellipse((22, 3, 25, 6)), ellipse((25, 3, 28, 6)))  # coração
    put(img, RED[0], (24, 7), (25, 7), (25, 8), (26, 7))
    return img


@DECK.card('hurt')
def hurt():
    """Machucou: Noa de bermuda, com um curativo no joelho; a pedra em que tropeçou."""
    img = scene('bairro')
    shape(img, GRAY, ellipse((33, 32, 39, 36)))
    ground_shadow(img, 20, 38, 14)
    x, y = 13, 13
    figure(img, x, y, 'sad')
    skin = ((240, 190, 130), (214, 156, 102), (250, 212, 162))
    for lx in (x + 3, x + 8):  # pernas de bermuda (pele no lugar da calça, contorno só dos lados)
        shape(img, skin, rect((lx, y + 20, lx + 2, y + 21)), outline=False)
        put(img, OUTLINE, (lx - 1, y + 20), (lx - 1, y + 21), (lx + 3, y + 20), (lx + 3, y + 21))
    put(img, (255, 250, 240), (x + 3, y + 20), (x + 4, y + 20), (x + 5, y + 20))  # curativo no joelho
    put(img, (232, 176, 196), (x + 4, y + 20))
    put(img, (214, 120, 110), (x + 4, y + 21))  # o machucado
    return img


@DECK.card('noise')
def noise():
    """Barulho: o rádio está alto demais; Noa fica incomodado."""
    img = scene('escola')
    table(img, 28, 46, 25)
    shape(img, GRAY, rrect((30, 14, 44, 25), 2))  # rádio
    shape(img, ((90, 92, 110), (70, 72, 90), (120, 122, 140)), ellipse((32, 17, 38, 23)))
    shape(img, YELLOW, rect((40, 17, 42, 19)))
    shape(img, GRAY, rect((41, 9, 41, 13)), outline=False)
    put(img, OUTLINE, (41, 9), (41, 10), (41, 11), (41, 12), (41, 13))
    sound_lines(img, 27, 18, -1)
    ground_shadow(img, 11, 38, 14)
    figure(img, 4, 13, 'worried')
    return img


@DECK.card('pause')
def pause():
    return request_pause()


@DECK.card('quiet')
def quiet():
    return request_quiet()


@DECK.card('push')
def push():
    """Empurrar: Noa empurra o Caio, que se desequilibra (opção que pode machucar)."""
    img = scene('bairro')
    ground_shadow(img, 9, 38, 14)
    ground_shadow(img, 29, 38, 14)
    side_figure(img, 2, 13, 'push', face='calm')
    side_figure(img, 22, 12, facing='left', face='open', **CAIO)  # 1 px acima: desequilibrado
    return img


@DECK.card('stop')
def stop():
    """Agora não / Eu não quero: Noa mostra a palma da mão, com calma."""
    img = scene('conversa')
    ground_shadow(img, 24, 38, 14)
    figure(img, 17, 13, 'stop')
    return img


@DECK.card('yes')
def yes():
    """Sim: Noa sorri e faz joinha."""
    img = scene('conversa')
    ground_shadow(img, 24, 38, 14)
    figure(img, 17, 13, 'yes')
    return img


@DECK.card('want')
def want():
    """Eu quero: Noa com a mão no peito, olhando o brinquedo que quer."""
    img = scene('conversa')
    table(img, 32, 46, 25)
    shape(img, RED, rrect((34, 18, 44, 23), 2))  # carrinho
    shape(img, GRAY, ellipse((35, 22, 38, 25)), ellipse((40, 22, 43, 25)))
    shape(img, ((168, 210, 230), (140, 190, 214), (200, 230, 240)), rect((37, 15, 41, 18)))
    ground_shadow(img, 13, 38, 14)
    figure(img, 6, 13, 'me')
    return img


@DECK.card('hourglass')
def hourglass():
    """Depois / esperar: a ampulheta na mesa; Noa espera, tranquilo."""
    img = scene('casa')
    table(img, 28, 46, 25)
    shape(img, WOOD, rect((32, 6, 42, 8)), rect((32, 23, 42, 25)))
    shape(img, ((232, 244, 250), (200, 224, 236), (255, 255, 255)),
          lambda d: d.polygon([(33, 9), (41, 9), (38, 15), (41, 22), (33, 22), (36, 15)], fill=1))
    shape(img, SAND, lambda d: d.polygon([(35, 11), (39, 11), (37, 14)], fill=1), outline=False)
    shape(img, SAND, rect((34, 19, 40, 21)), outline=False)
    put(img, SAND[1], (37, 16), (37, 18))
    ground_shadow(img, 12, 38, 14)
    figure(img, 5, 13, 'calm')
    return img


@DECK.card('hurry')
def hurry():
    """Fazer tudo bem rápido: Noa corre, com risquinhos de velocidade."""
    img = scene('bairro')
    ground_shadow(img, 26, 38, 16)
    side_figure(img, 19, 13, 'run', face='open')
    for y, x0 in ((19, 4), (24, 2), (29, 6)):
        img.paste((*OUTLINE[:3], 255), (x0, y, x0 + 8, y + 1))
    return img


@DECK.card('rest')
def rest():
    """Descansar: Noa deitado no sofá, de olhos fechados, de dia."""
    img = scene('casa')
    shape(img, ((222, 240, 246), (204, 228, 238), (236, 248, 250)), rect((30, 4, 44, 16)))  # janela de dia
    shape(img, WOOD, rect((29, 3, 45, 4)), rect((29, 16, 45, 17)), rect((29, 3, 30, 17)), rect((44, 3, 45, 17)))
    shape(img, YELLOW, ellipse((38, 6, 42, 10)))
    ground_shadow(img, 24, 38, 40)
    shape(img, SOFA, rrect((4, 18, 44, 30), 3))  # encosto
    shape(img, SOFA, rect((6, 28, 42, 35)))     # assento
    shape(img, WOOD, rect((7, 35, 9, 37)), rect((39, 35, 41, 37)))
    shape(img, ((140, 201, 218), (100, 168, 190), (180, 224, 236)), rrect((18, 23, 32, 29), 2))  # camiseta
    shape(img, ((70, 100, 150), (52, 76, 120), (100, 130, 180)), rect((31, 24, 40, 28)))      # calça
    shape(img, SOFA, rect((2, 22, 8, 34)), rect((40, 22, 46, 34)))  # braços do sofá
    head(img, 7, 15, face='closed')
    return img


def main():
    DECK.write('cartões do bloco comunicação')


if __name__ == '__main__':
    main()
