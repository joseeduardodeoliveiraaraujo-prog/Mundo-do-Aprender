"""Peças do zoológico desenhadas em código: portal de entrada, plaquinhas dos recintos,
acácia (árvore da savana) e capim seco.

Sem letras (a cena não desenha texto): o portal e as plaquinhas mostram as cabeças dos
animais, que qualquer criança reconhece. Mesmas regras das outras peças
(tools/closeup/pixkit.py): contorno #6b4b5b, luz em cima/esquerda, 3 tons.

Usado por build_atlas.py.  Prévia ampliada:  python tools/atlas/zoo_props.py <arquivo.png>
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'closeup'))
from pixkit import Image, ImageDraw, shape, rect, rrect, ellipse, rgba, OUTLINE, WOOD, WOOD_LIGHT  # noqa: E402

ACACIA = ((150, 178, 96), (120, 148, 78), (184, 206, 126))
BARK = ((150, 110, 80), (122, 88, 66), (176, 134, 98))
STRAW = ((222, 196, 116), (194, 164, 88), (240, 220, 150))
VINE = (128, 170, 104, 255)

# Cabeças dos animais (7×7) para o portal e as plaquinhas; cada letra é uma cor.
COLORS = {
    'o': OUTLINE, 'm': (184, 100, 56, 255), 'M': (150, 76, 46, 255), 'l': (240, 196, 124, 255),
    'g': (178, 186, 202, 255), 'G': (146, 154, 176, 255), 'p': (222, 186, 196, 255), 'w': (255, 255, 255, 255),
    'y': (240, 204, 120, 255), 's': (178, 112, 70, 255), 'h': (120, 76, 52, 255), 'k': (60, 44, 52, 255),
}
HEADS = {
    'lion': ['.mmmmm.', 'mmllllm', 'mlklklm', 'mlllllm', 'mllkllm', 'mmlllmm', '.mmmmm.'],
    'elephant': ['pgggggp', 'pgkgkgp', 'pgggggp', '.ggggg.', '.wgggw.', '...g...', '...g...'],
    'giraffe': ['.h...h.', '.yyyyy.', 'yykykyy', '.yyyyy.', '.ysyys.', '..yyy..', '..yyy..'],
}


def head(img, name, x, y):
    for dy, row in enumerate(HEADS[name]):
        for dx, char in enumerate(row):
            if char != '.':
                img.putpixel((x + dx, y + dy), COLORS[char])


def plaque(name):
    """Plaquinha do recinto: poste de madeira e placa clara com a cabeça do animal."""
    def draw():
        img = Image.new('RGBA', (16, 16))
        shape(img, WOOD, rect((7, 9, 8, 15)))
        shape(img, WOOD_LIGHT, rrect((2, 0, 13, 10), 2))
        head(img, name, 4, 2)
        return img
    return draw


def zoo_arch():
    """Portal da entrada (64×64): duas colunas altas, viga e placa com as três cabeças
    (bem acima da cabeça de quem passa pelo portão)."""
    img = Image.new('RGBA', (64, 64))
    shape(img, WOOD, rect((2, 10, 7, 63)), rect((56, 10, 61, 63)))           # colunas
    d = ImageDraw.Draw(img)
    for x in (4, 58):
        d.line([(x, 14), (x, 61)], fill=rgba(WOOD[2]))
    shape(img, WOOD, rrect((0, 8, 63, 15), 2))                                # viga
    shape(img, WOOD_LIGHT, rrect((12, 0, 51, 17), 3))                         # placa
    for i, name in enumerate(('lion', 'elephant', 'giraffe')):
        head(img, name, 16 + i * 12, 5)
    for x, y in ((1, 16), (3, 18), (2, 21), (60, 16), (62, 19), (61, 22), (9, 10), (54, 10)):
        d.point((x, y), fill=VINE)                                            # folhinhas na madeira
    return img


def acacia():
    """Acácia (32×32): tronco fino e torto, copa larga e achatada."""
    img = Image.new('RGBA', (32, 32))
    shape(img, BARK, lambda dd: dd.polygon([(14, 31), (18, 31), (17, 20), (16, 13), (14, 13), (15, 20)], fill=1),
          lambda dd: dd.line([(15, 18), (8, 11)], fill=1, width=2), lambda dd: dd.line([(16, 17), (23, 10)], fill=1, width=2))
    shape(img, ACACIA, ellipse((0, 4, 31, 13)), ellipse((5, 1, 26, 9)))
    d = ImageDraw.Draw(img)
    for x, y in ((6, 6), (11, 4), (18, 3), (24, 6), (9, 9), (20, 8), (27, 9)):
        d.point((x, y), fill=rgba(ACACIA[2]))
        d.point((x + 1, y), fill=rgba(ACACIA[2]))
    for x in range(3, 29, 4):
        d.point((x, 11), fill=rgba(ACACIA[1]))
    return img


def savanna_grass():
    """Capim seco da savana: folhas finas amarelas, sem contorno (como os tufos de grama)."""
    img = Image.new('RGBA', (16, 16))
    d = ImageDraw.Draw(img)
    for x, top, lean in ((3, 6, -1), (5, 3, 0), (7, 5, 1), (9, 2, 0), (11, 6, 1), (13, 8, 0), (6, 9, -1), (10, 9, 0)):
        d.line([(x, 15), (x + lean, top)], fill=rgba(STRAW[0]))
        d.point((x + lean, top), fill=rgba(STRAW[2]))
        d.line([(x, 15), (x, 13)], fill=rgba(STRAW[1]))
    return img


PIECES = {
    'zooArch': zoo_arch, 'acacia': acacia, 'savannaGrass': savanna_grass,
    'plaqueLion': plaque('lion'), 'plaqueElephant': plaque('elephant'), 'plaqueGiraffe': plaque('giraffe'),
}


def draw_zoo_props():
    return {name: fn() for name, fn in PIECES.items()}


if __name__ == '__main__':
    art = draw_zoo_props()
    sheet = Image.new('RGBA', (sum(im.width + 4 for im in art.values()) + 4, 44), (190, 214, 120, 255))
    x = 4
    for im in art.values():
        sheet.alpha_composite(im, (x, 42 - im.height))
        x += im.width + 4
    sheet.resize((sheet.width * 5, sheet.height * 5), Image.NEAREST).save(sys.argv[1])
    print('ok', list(art))
