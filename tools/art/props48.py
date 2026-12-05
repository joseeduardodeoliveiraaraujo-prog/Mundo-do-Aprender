"""Objetos comuns dos cartões-vinheta 48×40: mesa vista de perto, mesinha, lápis,
livro e mochila, com as cores de materiais que vários blocos usam.

As pessoas ficam em cardkit48.py, os cenários em scenes48.py e o elenco em cast48.py.
"""
from cardkit48 import W, H, YELLOW, GRAY, WOOD, rgba, shape, rect, rrect, put
from scenes48 import scene

DESK = ((222, 190, 146), (200, 164, 120), (236, 210, 172))
PAPER = ((255, 252, 244), (232, 226, 212), (255, 255, 255))
BAG = ((126, 166, 224), (96, 132, 196), (164, 194, 238))     # azul-claro: mochila, boné, caixa
PINK = ((232, 176, 196), (204, 140, 168), (248, 214, 226))    # rosa: borracha, sabonete, cortina
MINT = ((170, 206, 170), (128, 170, 140), (206, 230, 198))    # verde-claro: toalha, cobertor
WOOD_TIP = ((236, 206, 160), (214, 180, 130), (248, 226, 190))  # madeira apontada do lápis
GRAPHITE = (52, 40, 56)


def desk_closeup(kind='casa'):
    """Tampo da mesa visto de perto, ocupando a metade de baixo."""
    img = scene(kind)
    img.paste(rgba(DESK[0]), (0, 15, W, H))
    img.paste(rgba(DESK[2]), (0, 15, W, 16))
    img.paste(rgba(DESK[1]), (0, 16, W, 17))
    for y, x0 in ((24, 6), (31, 20), (37, 2)):  # veios da madeira, discretos
        img.paste(rgba(DESK[1]), (x0, y, x0 + 14, y + 1))
    return img


def table(img, x0, x1, top):
    """Mesinha de madeira: tampo e dois pés até o chão."""
    shape(img, WOOD, rect((x0 + 2, top + 2, x0 + 4, 35)), rect((x1 - 4, top + 2, x1 - 2, 35)))
    shape(img, WOOD, rect((x0, top, x1, top + 3)))


def pencil(img, x0, y0, length, colors=YELLOW, vertical=False):
    """Lápis com borracha rosa, corpo colorido e ponta apontada (deitado ou em pé)."""
    if vertical:
        shape(img, colors, rect((x0, y0 + 3, x0 + 3, y0 + length)))
        shape(img, WOOD_TIP, lambda d: d.polygon([(x0, y0 + 3), (x0 + 3, y0 + 3), (x0 + 1, y0)], fill=1))
        put(img, GRAPHITE, (x0 + 1, y0), (x0 + 2, y0))
        return
    shape(img, PINK, rrect((x0, y0, x0 + 3, y0 + 4), 1))
    shape(img, GRAY, rect((x0 + 3, y0, x0 + 5, y0 + 4)))
    shape(img, colors, rect((x0 + 5, y0, x0 + length, y0 + 4)))
    tip = x0 + length
    shape(img, WOOD_TIP, lambda d: d.polygon([(tip, y0), (tip, y0 + 4), (tip + 5, y0 + 2)], fill=1))
    put(img, GRAPHITE, (tip + 4, y0 + 2), (tip + 5, y0 + 2))
    put(img, colors[2], *[(x, y0 + 1) for x in range(x0 + 6, tip, 2)])


def book(img, x, y, colors, w=10, h=4):
    """Livro deitado visto de lado: capa colorida e uma faixa fina de páginas embaixo."""
    shape(img, colors, rect((x, y, x + w, y + h)))
    img.paste(rgba(colors[0]), (x + 1, y + 1, x + w, y + h - 1))  # capa na cor base (forma pequena)
    img.paste(rgba(PAPER[0]), (x + 2, y + h - 1, x + w, y + h))


def backpack(img, x, y, open_top=False):
    """Mochila azul de frente (12×13) com bolso e alças."""
    shape(img, BAG, rrect((x, y, x + 12, y + 13), 3))
    shape(img, BAG, rrect((x + 2, y + 7, x + 10, y + 12), 1))
    put(img, YELLOW[0], (x + 6, y + 9))
    if open_top:
        shape(img, ((80, 100, 150), (60, 80, 130), (100, 120, 170)), rect((x + 2, y + 1, x + 10, y + 3)), outline=False)
