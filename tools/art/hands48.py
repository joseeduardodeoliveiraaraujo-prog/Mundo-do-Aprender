"""Close das mãos para os cartões de higiene (48×40): pia, torneira, mãos grandes, água e espuma.

Num cartão de 48×40 a mão do corpo inteiro tem 3 px: não dá para mostrar
"esfregar" ou "enxaguar". Aqui a câmera chega perto, como nas cenas de perto do jogo.
"""
from cardkit48 import Image, SKIN, SHIRT, WATER, shape, ellipse, rect, rrect, put, paste
from scenes48 import scene

METAL = ((203, 211, 222), (159, 170, 187), (255, 255, 255))
PORCELAIN = ((250, 250, 246), (220, 226, 228), (255, 255, 255))
BASIN = ((214, 228, 232), (190, 208, 214), (232, 242, 244))
TAP_RED = ((214, 94, 86), (176, 68, 66), (236, 132, 120))
FOAM = ((255, 255, 255), (220, 232, 238), (255, 255, 255))
STREAM = (WATER[0], WATER[1], (255, 255, 255))


def sink_closeup():
    """Parede de azulejo e a borda da pia embaixo, vista de perto."""
    img = scene('banheiro')
    shape(img, PORCELAIN, rrect((-4, 27, 51, 46), 4))
    shape(img, BASIN, ellipse((5, 31, 42, 46)))
    return img


def faucet(img, x, y, handle=True):
    """Torneira de metal saindo da parede em (x, y). Devolve o ponto por onde sai a água."""
    if handle:
        shape(img, TAP_RED, rrect((x - 1, y - 5, x + 5, y - 2), 1))  # registro
        shape(img, METAL, rect((x + 1, y - 2, x + 3, y)))
    shape(img, METAL, rrect((x, y, x + 13, y + 4), 1), rect((x + 10, y, x + 13, y + 7)))
    put(img, METAL[2], (x + 2, y + 1), (x + 3, y + 1), (x + 4, y + 1))
    return (x + 11, y + 8)


def stream(img, x, y0, y1):
    """Filete de água parado (sem animação), com brilho branco."""
    shape(img, STREAM, rect((x - 1, y0, x + 1, y1)), outline=False)
    put(img, (255, 255, 255), *[(x - 1, yy) for yy in range(y0 + 1, y1, 3)])


def drops(img, *points):
    for x, y in points:
        put(img, WATER[0], (x, y), (x, y + 1))
        put(img, (255, 255, 255), (x, y))


def foam(img, *circles):
    """Bolhas de espuma: (centro x, centro y, raio)."""
    for cx, cy, r in circles:
        shape(img, FOAM, ellipse((cx - r, cy - r, cx + r, cy + r)))


def big_hand(img, x, y, skin=SKIN, mirror=False, cuff=SHIRT):
    """Mão grande (19×22) vista de frente, dedos para cima, com o punho da manga embaixo.

    (x, y) é o canto de cima à esquerda. Polegar à esquerda; `mirror` põe à direita.
    """
    layer = Image.new('RGBA', (20, 23), (0, 0, 0, 0))
    parts = [rrect((2, 7, 17, 17), 3), rrect((6, 15, 13, 22), 1), rrect((0, 9, 5, 13), 2)]
    for i, top in enumerate((2, 0, 1, 3)):  # dedos: 3 px de largura, 1 px de vão
        fx = 3 + i * 4
        parts.append(rrect((fx, top, fx + 2, 10), 1))
    shape(layer, skin, *parts)
    if cuff:
        shape(layer, cuff, rect((5, 19, 14, 22)))
    if mirror:
        layer = layer.transpose(Image.FLIP_LEFT_RIGHT)
    paste(img, layer, x, y)
