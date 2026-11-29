"""Animais do zoológico desenhados em código, vistos de lado e olhando para a esquerda.

Maiores que um bloco (como a vaca, 32×32), para terem forma reconhecível:
leão 24×20 (juba e cauda com tufo), elefante 32×24 (orelha grande, tromba e presa)
e girafa 24×32 (pescoço comprido, chifrinhos e manchas). Mesmas regras das outras
peças (tools/closeup/pixkit.py): contorno #6b4b5b, luz em cima/esquerda, 3 tons.

Usado por build_atlas.py.  Prévia ampliada:  python tools/atlas/zoo_animals.py <arquivo.png>
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'closeup'))
from pixkit import Image, ImageDraw, shape, rect, rrect, ellipse, rgba, OUTLINE, WHITE  # noqa: E402

LION = ((240, 196, 124), (212, 160, 92), (250, 220, 164))
MANE = ((184, 100, 56), (150, 76, 46), (210, 132, 78))
MUZZLE = ((246, 222, 180), (226, 196, 150), (255, 240, 212))
GRAY = ((178, 186, 202), (146, 154, 176), (208, 214, 226))
GRAY_BACK = ((156, 164, 184), (130, 138, 160), (178, 186, 202))
EAR_INNER = ((222, 186, 196), (200, 160, 174), (236, 206, 214))
GIRAFFE = ((240, 204, 120), (214, 168, 90), (250, 226, 164))
GIRAFFE_BACK = ((222, 182, 100), (196, 150, 76), (240, 204, 120))
SPOT = (178, 112, 70, 255)
HORN = ((150, 98, 66), (120, 76, 52), (178, 124, 88))
NOSE = (110, 70, 66, 255)
EYE = OUTLINE


def lion():
    """Leão de lado (32×24): juba grande cobrindo a cabeça e o peito, cauda comprida com tufo."""
    img = Image.new('RGBA', (32, 24))
    back = (LION[1], (176, 124, 66), LION[0])
    shape(img, back, rect((19, 14, 22, 23)), rect((25, 13, 28, 23)))         # pernas de trás (na sombra)
    d = ImageDraw.Draw(img)
    d.line([(29, 11), (30, 13), (30, 19)], fill=rgba(LION[1]))               # cauda
    d.line([(31, 12), (31, 19)], fill=OUTLINE)
    shape(img, MANE, ellipse((28, 18, 31, 22)))                              # tufo da cauda
    shape(img, LION, ellipse((10, 7, 30, 18)), rect((11, 14, 14, 23)), rect((16, 15, 19, 23)))  # corpo e patas da frente
    shape(img, MANE, ellipse((0, 0, 17, 20)), ellipse((6, 10, 15, 21)))      # juba (desce até o peito)
    for x, y in ((3, 3), (14, 4), (2, 13), (15, 13), (5, 17), (12, 18), (9, 19)):
        d.line([(x, y), (x + (1 if x < 9 else -1), y + 2)], fill=rgba(MANE[1]))  # mechas
    shape(img, LION, ellipse((3, 3, 12, 14)))                                # rosto
    shape(img, LION, ellipse((2, 1, 5, 4)), ellipse((10, 1, 13, 4)))         # orelhas
    shape(img, MUZZLE, ellipse((4, 9, 10, 14)), outline=False)               # focinho claro
    d.point((5, 7), fill=EYE)
    d.point((9, 7), fill=EYE)
    d.line([(6, 10), (8, 10)], fill=NOSE)                                    # nariz
    d.point((7, 11), fill=NOSE)
    d.line([(6, 12), (8, 12)], fill=OUTLINE)                                 # boca
    for x in (12, 17):                                                       # patas claras
        d.line([(x, 22), (x + 1, 22)], fill=rgba(MUZZLE[0]))
    return img


def elephant():
    """Elefante de três quartos (32×26): uma silhueta só (corpo, patas, cabeça e tromba),
    orelhas grandes dos dois lados da cabeça, patas de trás mais escuras só pela sombra."""
    img = Image.new('RGBA', (32, 26))
    shape(img, GRAY, ellipse((9, 3, 31, 20)),                                 # corpo
          rect((10, 15, 14, 25)), rect((16, 16, 20, 25)),                     # patas da frente
          rect((22, 15, 25, 24)), rect((27, 14, 30, 23)))                     # patas de trás
    d = ImageDraw.Draw(img)
    for x0, x1, y0, y1 in ((23, 24, 18, 23), (28, 29, 17, 22)):               # sombra das patas de trás
        d.rectangle((x0, y0, x1, y1), fill=rgba(GRAY_BACK[1]))
    d.line([(31, 9), (31, 13)], fill=OUTLINE)                                 # rabinho
    shape(img, GRAY, ellipse((0, 1, 9, 16)), ellipse((15, 0, 25, 15)))       # orelhas
    shape(img, EAR_INNER, ellipse((2, 4, 7, 13)), ellipse((17, 3, 23, 12)), outline=False)
    shape(img, GRAY, ellipse((5, 2, 19, 15)), rrect((10, 11, 14, 25), 2))    # cabeça e tromba
    d.line([(11, 18), (13, 18)], fill=rgba(GRAY[1]))
    d.line([(11, 21), (13, 21)], fill=rgba(GRAY[1]))                          # dobrinhas da tromba
    d.point((9, 8), fill=EYE)
    d.point((15, 8), fill=EYE)
    for x in (8, 16):                                                         # presas
        d.line([(x, 14), (x, 16)], fill=WHITE)
        d.point((x, 17), fill=OUTLINE)
    for x in (11, 13, 17, 19):                                                # unhas
        d.point((x, 24), fill=WHITE)
    return img


def giraffe():
    """Girafa de lado (24×32): uma silhueta só (corpo alto, pescoço comprido e pernas longas),
    manchas em mosaico, chifrinhos e orelha, cascos escuros e cauda com tufo."""
    img = Image.new('RGBA', (24, 32))
    d = ImageDraw.Draw(img)
    d.line([(22, 14), (23, 16), (23, 22)], fill=OUTLINE)                       # cauda
    shape(img, MANE, ellipse((21, 21, 23, 25)))                                # tufo da cauda
    shape(img, GIRAFFE, rrect((7, 12, 22, 20), 3),                             # corpo
          lambda dd: dd.polygon([(7, 17), (14, 13), (12, 5), (5, 5)], fill=1), # pescoço
          rect((8, 18, 10, 31)), rect((12, 18, 14, 31)),                       # pernas da frente
          rect((16, 18, 18, 31)), rect((20, 18, 22, 31)))                      # pernas de trás
    for x0 in (17, 21):                                                        # sombra das pernas de trás
        d.line([(x0, 21), (x0, 29)], fill=rgba(GIRAFFE[1]))
    shape(img, HORN, rect((5, 0, 6, 3)), rect((8, 0, 9, 3)))                   # chifrinhos
    shape(img, GIRAFFE, rrect((0, 3, 11, 9), 2), ellipse((10, 2, 13, 5)))      # cabeça e orelha
    shape(img, MUZZLE, rrect((0, 6, 4, 9), 1), outline=False)                  # focinho
    d.point((6, 5), fill=EYE)
    d.point((1, 7), fill=NOSE)
    d.line([(1, 9), (3, 9)], fill=OUTLINE)                                     # boca
    spots = [(8, 10), (9, 13), (7, 16)] + [(x, y) for y, xs in ((14, (11, 15, 19)), (17, (9, 13, 17))) for x in xs]
    for x0, y0 in spots:                                                       # manchas 2×2 em mosaico
        d.rectangle((x0, y0, x0 + 1, y0 + 1), fill=SPOT)
    for x0, y0 in ((21, 15), (20, 18)):
        d.point((x0, y0), fill=SPOT)
    for i in range(6):                                                         # crina
        d.point((12 - i // 3, 6 + i * 1.5), fill=rgba(HORN[0]))
    for x in (8, 12, 16, 20):                                                  # cascos
        d.line([(x + 1, 30), (x + 1, 30)], fill=NOSE)
    return img


PIECES = {'lion': lion, 'elephant': elephant, 'giraffe': giraffe}


def draw_zoo_animals():
    return {name: fn() for name, fn in PIECES.items()}


if __name__ == '__main__':
    art = draw_zoo_animals()
    sheet = Image.new('RGBA', (len(art) * 36, 36), (190, 214, 120, 255))
    for i, im in enumerate(art.values()):
        sheet.alpha_composite(im, (i * 36 + 2, 34 - im.height))
    sheet.resize((sheet.width * 6, sheet.height * 6), Image.NEAREST).save(sys.argv[1])
    print('ok', list(art))
