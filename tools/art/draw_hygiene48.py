"""Bloco "higiene e cuidado" no formato 48×40 (substitui 12 cartões de 32×32).

Ações com as mãos (torneira, sabão, esfregar, enxaguar, álcool em gel, toalha)
usam o close da pia (hands48.py); o resto mostra o Noa de corpo inteiro.
Mesmos nomes de assets/images/cards/. Saem em design/assets/cards-48/; build_cards48.py publica no app.

Uso, na pasta do projeto:  python tools/art/draw_hygiene48.py
"""
from cardkit48 import (
    SKIN, BLUE, YELLOW, GREEN, WHITE, WOOD, OUTLINE, shape, ellipse, rect, rrect, put, head,
)
from scenes48 import scene, ground_shadow
from deck48 import Deck
from props48 import BAG, PINK, MINT
from hands48 import (
    METAL, PORCELAIN, BASIN, FOAM, sink_closeup, faucet, stream, drops, foam, big_hand,
)
from poses48 import figure

SOAP = CURTAIN = PINK
TOWEL = MINT
CAP = BAG
DECK = Deck()


# ---------- close das mãos ----------
@DECK.card('faucet')
def faucet_card():
    """Abrir a torneira: a mão gira o registro; a água começa a cair."""
    img = sink_closeup()
    out = faucet(img, 16, 12)
    stream(img, out[0], out[1], 30)
    big_hand(img, 1, 2)
    return img


@DECK.card('soap')
def soap():
    """Passar sabão: as duas mãos seguram o sabonete; bolhas sobem."""
    img = sink_closeup()
    faucet(img, 17, 4, handle=False)
    big_hand(img, 2, 13)
    big_hand(img, 27, 13, mirror=True)
    shape(img, SOAP, rrect((16, 20, 31, 27), 2))
    put(img, SOAP[2], (18, 21), (19, 21), (20, 21))
    foam(img, (14, 12, 2), (34, 10, 2), (24, 15, 1))
    return img


@DECK.card('wash-hands')
def wash_hands():
    """Esfregar as mãos: uma mão sobre a outra, cheias de espuma."""
    img = sink_closeup()
    faucet(img, 17, 4, handle=False)
    big_hand(img, 6, 12)
    big_hand(img, 20, 10, mirror=True)
    foam(img, (16, 18, 3), (24, 22, 3), (30, 16, 2), (12, 26, 2), (20, 13, 2), (35, 24, 2))
    return img


@DECK.card('rinse')
def rinse():
    """Enxaguar: a água cai nas mãos e leva a espuma para a pia."""
    img = sink_closeup()
    out = faucet(img, 13, 2, handle=False)
    stream(img, out[0], out[1], 18)
    big_hand(img, 4, 15)
    big_hand(img, 25, 15, mirror=True)
    stream(img, out[0], 18, 23)
    foam(img, (20, 35, 2), (27, 37, 1), (14, 37, 1))
    drops(img, (19, 24), (30, 25), (16, 28))
    return img


@DECK.card('gel')
def gel():
    """Usar álcool em gel: aperta o frasco e uma gota cai na palma."""
    img = scene('banheiro')
    shape(img, PORCELAIN, rect((24, 33, 47, 39)))  # bancada
    shape(img, WHITE, rrect((30, 14, 42, 34), 2))  # frasco
    shape(img, ((200, 224, 236), (170, 200, 220), (230, 242, 248)), rect((31, 22, 41, 33)), outline=False)
    shape(img, BLUE, rect((34, 9, 38, 14)), rect((26, 9, 38, 11)))  # bomba e bico
    shape(img, BLUE, rect((34, 25, 38, 29)), outline=False)
    put(img, WHITE[2], (36, 25), (36, 26), (36, 27), (35, 27), (37, 27), (36, 28), (36, 29))  # rótulo com cruz
    big_hand(img, 8, 17)
    shape(img, ((200, 230, 240), (160, 204, 222), (255, 255, 255)), ellipse((25, 12, 28, 16)))  # a gota de gel
    return img


@DECK.card('towel')
def towel():
    """Secar com a toalha: as mãos apertam a toalha pendurada."""
    img = scene('banheiro')
    shape(img, WOOD, rect((2, 4, 30, 6)))  # suporte
    shape(img, TOWEL, rect((5, 6, 27, 36)))
    for y in (29, 31):
        shape(img, ((255, 255, 255), (230, 240, 230), (255, 255, 255)), rect((6, y, 26, y)), outline=False)
    big_hand(img, 13, 14, mirror=True)
    big_hand(img, 26, 12, mirror=True)
    drops(img, (40, 20), (43, 26))
    return img


# ---------- corpo inteiro ----------
@DECK.card('toothbrush')
def toothbrush():
    """Escovar os dentes: a escova na boca, com espuma; a pia ao lado."""
    img = scene('banheiro')
    shape(img, PORCELAIN, rrect((33, 20, 47, 26), 2), rect((37, 26, 43, 37)))  # pia de coluna
    shape(img, METAL, rect((39, 16, 41, 20)))
    ground_shadow(img, 22, 38, 14)
    x, y = 15, 13
    figure(img, x, y, 'brushing')
    shape(img, BLUE, rect((x + 9, y + 9, x + 16, y + 10)))  # cabo da escova
    shape(img, WHITE, rect((x + 6, y + 8, x + 9, y + 10)), outline=False)  # cabeça da escova com espuma
    put(img, FOAM[1], (x + 5, y + 10), (x + 10, y + 11))
    return img


@DECK.card('shower')
def shower():
    """Tomar banho: Noa na banheira, debaixo do chuveiro."""
    img = scene('banheiro')
    shape(img, CURTAIN, rect((0, 0, 6, 30)))
    for x in (2, 4):
        put(img, CURTAIN[1], *[(x, yy) for yy in range(3, 29)])
    shape(img, METAL, rect((36, 0, 38, 5)), rrect((26, 4, 38, 8), 1))  # cano e chuveiro
    for x in (28, 31, 34):
        for yy in (11, 15, 19):
            put(img, (124, 195, 221), (x - (yy - 11) // 4, yy), (x - (yy - 11) // 4, yy + 1))
    x, y = 17, 13
    shape(img, SKIN, rrect((x + 1, y + 10, x + 12, y + 20), 3))  # ombros
    head(img, x, y, face='closed')
    shape(img, PORCELAIN, rrect((4, 26, 44, 39), 3))  # banheira
    foam(img, (12, 26, 2), (17, 25, 2), (30, 26, 2), (36, 25, 1))
    return img


@DECK.card('wash')
def wash():
    """Fazer a higiene: Noa lava o rosto na pia, com as mãos molhadas."""
    img = scene('banheiro')
    x, y = 16, 11
    figure(img, x, y, 'resting')
    for hx in (x - 3, x + 14):  # mãos no rosto
        shape(img, SKIN, rrect((hx, y + 5, hx + 3, y + 10), 1))
    drops(img, (x - 5, y + 3), (x + 19, y + 2), (x + 8, y - 4), (x - 2, y - 1))
    shape(img, PORCELAIN, rrect((6, 27, 42, 39), 3))  # pia na frente
    shape(img, BASIN, ellipse((12, 29, 36, 35)))
    shape(img, METAL, rect((22, 24, 25, 28)))
    return img


@DECK.card('clothes')
def clothes():
    """Escolher a roupa: uma camiseta em cada mão; o armário aberto atrás."""
    img = scene('casa')
    shape(img, WOOD, rect((2, 3, 46, 27)))  # armário
    shape(img, ((214, 178, 136), (196, 154, 108), (226, 196, 158)), rect((5, 6, 43, 26)), outline=False)  # fundo claro
    img.paste((*WOOD[2], 255), (5, 8, 44, 9))  # cabideiro
    ground_shadow(img, 24, 38, 14)
    x, y = 17, 13
    figure(img, x, y, 'choosing')
    for sx, colors in ((x - 10, GREEN), (x + 17, YELLOW)):  # as duas camisetas
        shape(img, colors, rect((sx, y + 11, sx + 8, y + 14)), rect((sx + 2, y + 11, sx + 6, y + 20)))
        put(img, OUTLINE, (sx + 3, y + 11), (sx + 4, y + 12), (sx + 5, y + 11))
    return img


@DECK.card('cap')
def cap():
    """Boné: Noa sorri com o boné azul, num dia de sol."""
    img = scene('bairro')
    shape(img, YELLOW, ellipse((38, 3, 44, 9)))
    ground_shadow(img, 24, 38, 14)
    x, y = 17, 13
    figure(img, x, y, 'happy')
    shape(img, CAP, ellipse((x - 1, y - 4, x + 14, y + 4)))   # copa do boné, acima dos olhos
    shape(img, CAP, rrect((x - 2, y + 2, x + 15, y + 4), 1))  # aba
    put(img, CAP[2], (x + 3, y - 2), (x + 4, y - 2), (x + 2, y - 1))
    put(img, WHITE[0], (x + 6, y - 4), (x + 7, y - 4))  # botão no alto
    return img


@DECK.card('sneakers')
def sneakers():
    """Tênis: o par de tênis no chão do quarto, de perto."""
    img = scene('casa')
    for x0, y0 in ((4, 20), (24, 24)):
        ground_shadow(img, x0 + 10, y0 + 12, 20)
        shape(img, BLUE, rrect((x0, y0, x0 + 13, y0 + 9), 3), rrect((x0, y0 + 4, x0 + 19, y0 + 9), 3))
        shape(img, WHITE, rect((x0, y0 + 9, x0 + 20, y0 + 11)))  # sola
        shape(img, WHITE, rect((x0 + 3, y0 + 1, x0 + 9, y0 + 2)), outline=False)  # boca do tênis
        for i in range(3):  # cadarço
            put(img, WHITE[2], (x0 + 9 + i * 2, y0 + 4), (x0 + 10 + i * 2, y0 + 5))
    return img


def main():
    DECK.write('cartões do bloco higiene')


if __name__ == '__main__':
    main()
