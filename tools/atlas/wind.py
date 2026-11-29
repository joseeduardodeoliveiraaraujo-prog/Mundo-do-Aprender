"""Quadro de vento das árvores e arbustos: a parte de cima da copa deslocada 1 pixel.

O jogo alterna devagar entre o desenho parado e este (js/games/world/ambient.js), e cada
árvore tem o seu ritmo. Só a copa mexe: o tronco e a base ficam no lugar, sem tremer.
Deslocamento de pixel inteiro (nada de rotação ou meio pixel, que borram a pixel art).

Usado por build_atlas.py, que cria '<nome>Wind' para cada peça de WINDY.
Prévia:  python tools/atlas/wind.py <atlas.png> <atlas.js> <previa.png>
"""
import re
import sys

from PIL import Image

WINDY = ['treeOak', 'treeOakFruit', 'treePine', 'treeTall', 'treeBig', 'treeApple', 'acacia', 'bush']


def wind_frame(im, shift=1):
    """Copia `im` com a metade de cima da copa deslocada `shift` pixels para a direita."""
    w, h = im.size
    alpha = im.getchannel('A')
    widths = []
    for y in range(h):
        xs = [x for x in range(w) if alpha.getpixel((x, y))]
        widths.append(xs[-1] - xs[0] + 1 if xs else 0)
    widest = max(widths)
    # base da copa: a última linha (de baixo para cima) ainda larga; abaixo dela é tronco
    canopy_bottom = max(y for y, width in enumerate(widths) if width >= widest * 0.6)
    canopy_top = next(y for y, width in enumerate(widths) if width)
    cut = canopy_top + (canopy_bottom - canopy_top + 1) // 2
    out = im.copy()
    top = im.crop((0, 0, w, cut))
    out.paste(Image.new('RGBA', (w, cut)), (0, 0))
    out.alpha_composite(top, (shift, 0))
    return out


if __name__ == '__main__':
    atlas = Image.open(sys.argv[1]).convert('RGBA')
    index = open(sys.argv[2], encoding='utf-8').read()
    frames = []
    for name in WINDY:
        x, y, w, h = map(int, re.search(r'\s' + name + r': \[(\d+), (\d+), (\d+), (\d+)\]', index).groups())
        im = atlas.crop((x, y, x + w, y + h))
        frames += [im, wind_frame(im)]
    sheet = Image.new('RGBA', (sum(f.width + 4 for f in frames), 52), (190, 214, 120, 255))
    x = 2
    for f in frames:
        sheet.alpha_composite(f, (x, 50 - f.height))
        x += f.width + 4
    sheet.resize((sheet.width * 4, sheet.height * 4), Image.NEAREST).save(sys.argv[3])
    print('ok')
