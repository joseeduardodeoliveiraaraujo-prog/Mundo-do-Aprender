"""Acrescenta ao atlas pronto as peças próprias que ainda não estão nele, sem os pacotes de arte.

build_atlas.py monta o atlas inteiro, mas precisa do Sprout Lands e do Ninja Adventure, que não
ficam no projeto (licença). Este script serve para quando só mudaram peças desenhadas em código:
põe as peças novas em prateleiras no fim de atlas.png e grava o índice de novo. As peças que já
existem não saem do lugar; uma peça desenhada em código que mudou (ex.: o balanço ficou maior) tem o
lugar antigo apagado e vai para o fim, como uma peça nova.

Uso, na pasta do projeto:  python tools/atlas/add_pieces.py .
"""
import re, sys
from PIL import Image
from atlas_io import write_index
from playground import draw_playground

PROJECT = sys.argv[1]
PNG = f'{PROJECT}/assets/images/world/atlas.png'
atlas = Image.open(PNG).convert('RGBA')
index = open(f'{PROJECT}/js/data/world/atlas.js', encoding='utf-8').read()
frames = {m.group(1): [int(v) for v in m.group(2).split(',')]
          for m in re.finditer(r'^\s+"?([\w-]+)"?: \[([\d, ]+)\]', index, re.M)}
piece = lambda name: atlas.crop((frames[name][0], frames[name][1], frames[name][0] + frames[name][2], frames[name][1] + frames[name][3]))

drawn = draw_playground({n: piece(n) for n in frames if n.startswith(('dirt', 'noa-down', 'personKid'))})
new = {name: im for name, im in drawn.items() if name not in frames or piece(name).tobytes() != im.tobytes() or piece(name).size != im.size}
if not new:
    print('nada a acrescentar'); sys.exit(0)
for name in [n for n in new if n in frames]:                     # desenho mudou: apaga o lugar antigo
    fx, fy, fw, fh = frames.pop(name)
    atlas.paste((0, 0, 0, 0), (fx, fy, fx + fw, fy + fh))

x, y, shelf, placed = 0, atlas.height, 0, []
for name, im in sorted(new.items(), key=lambda kv: (-kv[1].height, kv[0])):
    if x + im.width > atlas.width:
        x = 0; y += shelf; shelf = 0
    frames[name] = [x, y, im.width, im.height]
    placed.append((im, x, y))
    x += im.width; shelf = max(shelf, im.height)
out = Image.new('RGBA', (atlas.width, y + shelf), (0, 0, 0, 0))
out.alpha_composite(atlas)
for im, px, py in placed:
    out.alpha_composite(im, (px, py))
out.save(PNG, optimize=True)
write_index(PROJECT, frames, out.size)
print('atlas', out.width, out.height, len(frames), 'peças; novas:', ', '.join(sorted(new)))
