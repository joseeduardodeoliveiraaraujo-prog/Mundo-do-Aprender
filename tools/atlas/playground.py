"""Parquinho da praça, desenhado em código (paleta do Sprout Lands): balanço, gangorra e o chão
de areia (as peças de terra do atlas, clareadas).

Usado por build_atlas.py e por add_pieces.py. Mesmas regras de tools/closeup/pixkit.py: contorno
#6b4b5b por dentro, luz em cima/esquerda, sombra embaixo/direita, 3 tons por material. Brinquedos
parados: nada balança sozinho.

Prévia ampliada:  python tools/atlas/playground.py <arquivo.png>
"""
import sys, colorsys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'closeup'))
from pixkit import Image, ImageDraw, shape, rect, rrect, OUTLINE, WOOD, METAL  # noqa: E402

T = 16
SHADOW = (80, 64, 134, 64)
SEAT_BLUE = ((122, 160, 204), (96, 128, 178), (160, 194, 226))
SEAT_RED = ((214, 128, 104), (184, 102, 88), (236, 162, 132))
PLANK = ((206, 164, 116), (176, 132, 96), (226, 192, 146))
ROPE = (146, 138, 156, 255)

# Peças de terra que viram areia (mesmos nomes, com "sand" no lugar de "dirt").
SAND_SUFFIXES = ['9TL', '9T', '9TR', '9L', '9C', '9R', '9BL', '9B', '9BR', 'VTop', 'VMid', 'VBottom', 'HLeft', 'HMid', 'HRight', 'Dot']


def shadow(img, box):
    layer = Image.new('RGBA', img.size)
    ImageDraw.Draw(layer).ellipse(box, fill=SHADOW)
    img.alpha_composite(layer)


def swing():
    """Balanço com dois assentos (2 × 2 blocos): traves de madeira, cordas e assentos parados."""
    img = Image.new('RGBA', (2 * T, 2 * T))
    shadow(img, (1, 26, 30, 31))
    for x in (9, 12, 19, 22):                                              # cordas, atrás das traves
        ImageDraw.Draw(img).line((x, 6, x, 20), fill=ROPE)
    shape(img, WOOD, rect((2, 6, 5, 29)), rect((26, 6, 29, 29)))            # pés
    shape(img, WOOD, rrect((1, 3, 30, 7), 1))                               # trave de cima
    shape(img, SEAT_BLUE, rrect((7, 20, 14, 23), 1))
    shape(img, SEAT_RED, rrect((17, 20, 24, 23), 1))
    return img


def seesaw():
    """Gangorra (2 blocos de largura): tábua inclinada, apoio no meio e um assento de cada cor."""
    img = Image.new('RGBA', (2 * T, 18))
    shadow(img, (3, 13, 28, 17))
    shape(img, METAL, lambda d: d.polygon([(11, 17), (14, 9), (17, 9), (20, 17)], fill=1))   # apoio
    shape(img, PLANK, lambda d: d.polygon([(1, 10), (30, 3), (30, 8), (1, 15)], fill=1))     # tábua
    shape(img, SEAT_BLUE, lambda d: d.polygon([(1, 10), (8, 8), (8, 13), (1, 15)], fill=1))
    shape(img, SEAT_RED, lambda d: d.polygon([(23, 5), (30, 3), (30, 8), (23, 10)], fill=1))
    shape(img, WOOD, rect((9, 3, 11, 9)), rect((8, 2, 12, 4)))                               # apoios das mãos
    shape(img, WOOD, rect((20, 0, 22, 6)), rect((19, 0, 23, 2)))
    return img


def to_sand(dirt):
    """Peça de terra → areia: mais clara e amarelada, com o mesmo recorte (a grama aparece em volta)."""
    out = dirt.copy(); px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, a = px[x, y]
            if a == 0 or (r, g, b) == OUTLINE[:3]: continue
            _, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            r, g, b = colorsys.hls_to_rgb(0.125, min(0.93, light * 0.45 + 0.52), min(1, sat * 0.9 + 0.1))
            px[x, y] = (round(r * 255), round(g * 255), round(b * 255), a)
    return out


def draw_playground(pieces):
    """Peças do parquinho. `pieces`: peças já cortadas do atlas (para tirar a areia da terra)."""
    art = {'swing': swing(), 'seesaw': seesaw()}
    art.update({f'sand{s}': to_sand(pieces[f'dirt{s}']) for s in SAND_SUFFIXES})
    return art


if __name__ == '__main__':
    art = {'swing': swing(), 'seesaw': seesaw()}
    sheet = Image.new('RGBA', (96, 44), (247, 235, 198, 255))
    sheet.alpha_composite(art['swing'], (8, 6)); sheet.alpha_composite(art['seesaw'], (52, 20))
    sheet.resize((sheet.width * 8, sheet.height * 8), Image.NEAREST).save(sys.argv[1])
    print('ok', list(art))
