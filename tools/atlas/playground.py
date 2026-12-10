"""Parquinho da praça, desenhado em código (paleta do Sprout Lands): balanço, gangorra e o chão
de areia (as peças de terra do atlas, clareadas).

Usado por build_atlas.py e por add_pieces.py. Mesmas regras de tools/closeup/pixkit.py: contorno
#6b4b5b por dentro, luz em cima/esquerda, sombra embaixo/direita, 3 tons por material. Brinquedos
parados: nada balança sozinho. Os quadros '<brinquedo>Ride<n>' (Noa brincando) só aparecem quando
a criança leva o Noa até o brinquedo (js/games/world/rides.js).

Prévia ampliada:  python tools/atlas/playground.py <arquivo.png>
"""
import re, sys, colorsys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'closeup'))
from pixkit import Image, ImageDraw, shape, rect, rrect, OUTLINE, WOOD, METAL  # noqa: E402

T = 16
SHADOW = (80, 64, 134, 64)
SEAT_BLUE = ((122, 160, 204), (96, 128, 178), (160, 194, 226))
SEAT_RED = ((214, 128, 104), (184, 102, 88), (236, 162, 132))
PLANK = ((206, 164, 116), (176, 132, 96), (226, 192, 146))
ROPE = (146, 138, 156, 255)
SHOE = ((86, 92, 128), (86, 92, 128), (86, 92, 128))

# Peças de terra que viram areia (mesmos nomes, com "sand" no lugar de "dirt").
SAND_SUFFIXES = ['9TL', '9T', '9TR', '9L', '9C', '9R', '9BL', '9B', '9BR', 'VTop', 'VMid', 'VBottom', 'HLeft', 'HMid', 'HRight', 'Dot']


def shadow(img, box):
    layer = Image.new('RGBA', img.size)
    ImageDraw.Draw(layer).ellipse(box, fill=SHADOW)
    img.alpha_composite(layer)


def swing(rider=None, dy=0):
    """Balanço com dois assentos (3 × 2,5 blocos): traves de madeira, cordas e assentos.

    `rider`: figura de 16 × 16 sentada no assento azul (o Noa); `dy` leva o assento para trás
    (negativo: sobe na tela) ou para a frente (positivo: desce). Sem `rider`, fica parado e vazio.
    """
    img = Image.new('RGBA', (3 * T, 40))
    shadow(img, (2, 34, 45, 39))
    seat = 28 + dy                                                          # topo do assento azul
    draw = ImageDraw.Draw(img)
    for x in (25, 40):                                                      # cordas do assento vermelho
        draw.line((x, 6, x, 28), fill=ROPE)
    for x in (7, 21):                                                       # cordas do assento azul
        draw.line((x, 6, x, seat), fill=ROPE)
    shape(img, WOOD, rect((2, 6, 5, 37)), rect((42, 6, 45, 37)))            # pés
    shape(img, WOOD, rrect((1, 3, 46, 7), 1))                               # trave de cima
    if rider is not None:
        img.alpha_composite(rider, (6, seat - 12))                          # sentado: o assento cobre a barriga
        for x in (7, 21):                                                   # mãos nas cordas
            draw.line((x, seat - 5, x, seat), fill=ROPE)
        shape(img, SHOE, rect((9, seat + 4, 11, seat + 5)), rect((17, seat + 4, 19, seat + 5)), outline=False)
    shape(img, SEAT_BLUE, rrect((6, seat, 22, seat + 3), 1))
    shape(img, SEAT_RED, rrect((24, 28, 41, 31), 1))
    return img


def seesaw(left=None, right=None, tilt=4):
    """Gangorra (3 × 2 blocos): tábua, apoio no meio e um assento de cada cor.

    `tilt`: quanto o lado azul (esquerda) está abaixo do meio, em pixels (negativo: está acima).
    `left`/`right`: figuras de 16 × 16 sentadas em cada ponta (o Noa e o Caio).
    """
    img = Image.new('RGBA', (3 * T, 2 * T))
    shadow(img, (3, 27, 44, 31))
    mid = 21
    y_at = lambda x: mid + tilt - (2 * tilt) * x / 47                      # meio da tábua na coluna x
    shape(img, METAL, lambda d: d.polygon([(19, 31), (22, mid), (25, mid), (28, 31)], fill=1))   # apoio
    for rider, x in ((left, 0), (right, 32)):
        if rider is not None:
            img.alpha_composite(rider, (x, round(y_at(x + 8)) - 16))   # a tábua cobre só a barriga
    band = lambda x0, x1: (lambda d: d.polygon([(x0, y_at(x0) - 2), (x1, y_at(x1) - 2), (x1, y_at(x1) + 2), (x0, y_at(x0) + 2)], fill=1))
    shape(img, PLANK, band(1, 46))
    shape(img, SEAT_BLUE, band(1, 11))
    shape(img, SEAT_RED, band(36, 46))
    for x in (15, 31):                                                      # apoios das mãos
        top = round(y_at(x + 1)) - 7
        shape(img, WOOD, rect((x, top + 1, x + 2, top + 6)), rect((x - 1, top, x + 3, top + 2)))
    return img


SWING_STEPS = {'swingRide0': -3, 'swingRide1': 0, 'swingRide2': 3}       # para trás, parado, para a frente
SEESAW_STEPS = {'seesawRide0': 4, 'seesawRide1': 0, 'seesawRide2': -4}   # Noa embaixo, no meio, em cima


def playground_art(noa, kid):
    """Brinquedos parados e os quadros com o Noa (e o Caio, na gangorra) brincando."""
    art = {'swing': swing(), 'seesaw': seesaw()}
    art.update({name: swing(noa, dy) for name, dy in SWING_STEPS.items()})
    art.update({name: seesaw(noa, kid, tilt) for name, tilt in SEESAW_STEPS.items()})
    return art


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
    art = playground_art(pieces['noa-down-0'], pieces['personKid'])
    art.update({f'sand{s}': to_sand(pieces[f'dirt{s}']) for s in SAND_SUFFIXES})
    return art


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[2]
    atlas = Image.open(root / 'assets/images/world/atlas.png').convert('RGBA')
    frames = dict(re.findall(r'^\s+"?([\w-]+)"?: \[(\d+, \d+, \d+, \d+)\]', (root / 'js/data/world/atlas.js').read_text(encoding='utf-8'), re.M))
    crop = lambda name: (lambda x, y, w, h: atlas.crop((x, y, x + w, y + h)))(*map(int, frames[name].split(', ')))
    art = playground_art(crop('noa-down-0'), crop('personKid'))
    sheet = Image.new('RGBA', (4 * 52 + 4, 84), (247, 235, 198, 255))
    for i, name in enumerate(['swing', 'swingRide0', 'swingRide1', 'swingRide2']):
        sheet.alpha_composite(art[name], (4 + i * 52, 2))
    for i, name in enumerate(['seesaw', 'seesawRide0', 'seesawRide1', 'seesawRide2']):
        sheet.alpha_composite(art[name], (4 + i * 52, 48))
    sheet.resize((sheet.width * 6, sheet.height * 6), Image.NEAREST).save(sys.argv[1])
    print('ok', list(art))
