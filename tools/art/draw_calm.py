"""Cena do "Cantinho da calma" em pixel art (96×60): assets/images/world/calm-corner.png.

Um canto calmo de uma sala: janela com cortina, quadro, estante com planta,
pufe verde em cima do tapete e mesinha. Cores suaves, sem padrões; mostrada em
tamanhos inteiros (2×, 3× ou 4×) no Cantinho da calma (css/world-calm.css).
Mesma paleta, contorno e luz dos cartões (cardkit48.py).

Uso, na pasta do projeto:  python tools/art/draw_calm.py [previa.png]
"""
import sys
from pathlib import Path

from cardkit48 import (
    Image, GREEN, LEAF, PURPLE, YELLOW, CORAL, WOOD, WHITE, rgba, shape, ellipse, rect, rrect,
)
from props48 import MINT

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'assets/images/world/calm-corner.png'
W, H = 96, 60
FLOOR = 40  # primeira linha do chão
WALL = ((236, 242, 236), (246, 250, 246))             # parede e faixa de luz no alto
GROUND = ((232, 214, 184), (243, 229, 204), (220, 198, 164))  # chão, linha clara, tábuas
SKY = ((206, 228, 240), (186, 212, 230), (226, 240, 248))
RUG = ((190, 214, 232), (164, 192, 216), (212, 230, 242))
SHADOW = (80, 64, 134, 64)  # sombra no chão: #504086 a 25%


def put(img, color, *points):
    for point in points:
        img.putpixel(point, rgba(color))


def ground_shadow(img, x0, x1, y):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for x in range(x0, x1 + 1):
        layer.putpixel((x, y), SHADOW)
    img.alpha_composite(layer)


def room():
    img = Image.new('RGBA', (W, H), rgba(WALL[0]))
    img.paste(rgba(WALL[1]), (0, 0, W, 2))
    img.paste(rgba(GROUND[0]), (0, FLOOR, W, H))
    img.paste(rgba(WOOD[1]), (0, FLOOR - 2, W, FLOOR))  # rodapé
    img.paste(rgba(WOOD[2]), (0, FLOOR - 2, W, FLOOR - 1))
    img.paste(rgba(GROUND[1]), (0, FLOOR, W, FLOOR + 1))
    for y, joints in ((46, (14, 52, 80)), (52, (30, 66)), (58, (8, 44, 86))):  # tábuas do piso
        img.paste(rgba(GROUND[2]), (0, y, W, y + 1))
        for x in joints:
            img.paste(rgba(GROUND[2]), (x, y - 3, x + 1, y))
    return img


def window(img):
    shape(img, WOOD, rect((8, 7, 36, 30)))
    shape(img, SKY, rect((10, 9, 21, 28)), rect((23, 9, 34, 28)))
    img.paste(rgba(WOOD[0]), (10, 18, 35, 19))  # travessa
    shape(img, WOOD, rect((6, 30, 38, 32)))  # peitoril
    shape(img, PURPLE, rrect((6, 4, 38, 10), 2))  # cortina curta
    for x in (12, 18, 24, 30):
        put(img, PURPLE[1], (x, 7), (x, 8))


def picture(img):
    shape(img, WOOD, rect((46, 12, 60, 23)))
    shape(img, WHITE, rect((48, 14, 58, 21)), outline=False)
    shape(img, GREEN, lambda d: d.polygon([(49, 21), (53, 16), (57, 21)], fill=1), outline=False)
    put(img, YELLOW[0], (56, 15), (57, 15), (56, 16), (57, 16))


def shelf(img):
    shape(img, WOOD, rect((68, 20, 90, 22)), rect((68, 33, 90, 35)))
    shape(img, WOOD, rect((70, 22, 71, 33)), rect((87, 22, 88, 33)))
    shape(img, CORAL, rect((77, 29, 82, 33)))  # vaso
    shape(img, LEAF, ellipse((75, 23, 79, 29)), ellipse((79, 22, 84, 29)))


def pouf_and_table(img):
    shape(img, RUG, ellipse((4, 47, 46, 57)))
    shape(img, MINT, lambda d: d.chord((12, 37, 38, 67), 180, 360, fill=1))  # pufe: meia bola em cima do tapete
    ground_shadow(img, 52, 78, 57)
    shape(img, WOOD, rect((54, 45, 56, 56)), rect((74, 45, 76, 56)))  # pés da mesinha
    shape(img, WOOD, rect((51, 42, 79, 45)))


def draw():
    img = room()
    window(img)
    picture(img)
    shelf(img)
    pouf_and_table(img)
    return img


def main():
    img = draw()
    assert img.size == (W, H)
    img.save(OUT)
    print(f'ok {OUT}')
    if len(sys.argv) > 1:
        img.resize((W * 5, H * 5), Image.NEAREST).save(sys.argv[1])


if __name__ == '__main__':
    main()
