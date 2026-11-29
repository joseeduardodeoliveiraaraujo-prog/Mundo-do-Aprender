"""Desenha a cena de perto do cadeado do zoológico (quebra-cabeça que abre o portão).

Uso, na pasta do projeto: python tools/closeup/draw_zoo_lock.py . <pasta-para-a-previa>
Desenha em 192×128 e salva cada peça ampliada 2× (cena final 384×256):
  assets/images/world/closeup/zoo-lock/*.png
O portão de madeira tem uma placa de metal com três sombras (leão, girafa, elefante). Embaixo,
na grama, ficam medalhas de madeira com os animais: os três da savana e a vaca (não serve).
Os animais vêm do atlas do mapa (os mesmos que a criança vê no zoológico, até 32 px:
tools/atlas/zoo_animals.py; a girafa tem 40 px de altura); por isso os buracos e as medalhas têm 38×46.
As posições das peças na cena ficam em js/data/world/closeups/zooLock.js (em px da cena).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pixkit import *  # noqa

ROOT = Path(sys.argv[1])
PREVIEW = Path(sys.argv[2])
OUT = ROOT / 'assets/images/world/closeup/zoo-lock'
OUT.mkdir(parents=True, exist_ok=True)
SCALE = 2
W, H = 192, 128
SLOT_W, SLOT_H = 38, 46
SLOTS = {'lion': 30, 'giraffe': 77, 'elephant': 124}        # x de cada sombra (y = SLOT_Y)
SLOT_Y = 10
TOKENS = {'elephant': 14, 'cow': 60, 'lion': 106, 'giraffe': 152}   # x de cada medalha (y = TOKEN_Y)
TOKEN_Y = 76
GRASS = ((192, 212, 112), (164, 190, 96), (212, 228, 150))
SHADOW = (110, 104, 132, 255)
atlas = Image.open(ROOT / 'assets/images/world/atlas.png').convert('RGBA')
index = (ROOT / 'js/data/world/atlas.js').read_text(encoding='utf-8')
parts = {}


def sprite(name):
    """Animal do atlas, recortado no desenho (sem a parte transparente)."""
    x, y, w, h = map(int, re.search(r'\s' + name + r': \[(\d+), (\d+), (\d+), (\d+)\]', index).groups())
    im = atlas.crop((x, y, x + w, y + h))
    return im.crop(im.getbbox())


def centered(base, im):
    base.alpha_composite(im, ((base.width - im.width) // 2, (base.height - im.height) // 2 + 1))


def save(img, name):
    parts[name] = img
    img.resize((img.width * SCALE, img.height * SCALE), Image.NEAREST).save(OUT / f'{name}.png')
    return img


def background():
    img = Image.new('RGBA', (W, H), rgba(GRASS[0]))
    d = ImageDraw.Draw(img)
    shape(img, WOOD, rect((0, -1, W - 1, 68)))                                     # portão
    for x in range(12, W, 12):                                                    # tábuas
        d.line([(x, 0), (x, 67)], fill=rgba(WOOD[1]))
    shape(img, METAL, rrect((22, 4, 169, 62), 3))                                 # placa do cadeado
    for x, y in ((25, 7), (166, 7), (25, 59), (166, 59)):                         # parafusos
        d.point((x, y), fill=OUTLINE)
    for x, y in ((8, 78), (50, 124), (98, 122), (146, 124), (186, 80), (6, 120), (184, 122)):  # tufos
        d.line([(x, y), (x - 1, y - 3)], fill=rgba(GRASS[1]))
        d.line([(x + 2, y), (x + 3, y - 3)], fill=rgba(GRASS[1]))
    return save(img, 'background')


def slot(animal):
    """Sombra do animal num buraco da placa (mostra o formato)."""
    img = Image.new('RGBA', (SLOT_W, SLOT_H))
    shape(img, ((150, 158, 176), (130, 138, 158), (176, 184, 198)), rrect((0, 0, SLOT_W - 1, SLOT_H - 1), 3))
    silhouette = sprite(animal)
    alpha = silhouette.getchannel('A').point(lambda a: 255 if a > 0 else 0)
    flat = Image.new('RGBA', silhouette.size, SHADOW)
    flat.putalpha(alpha)
    centered(img, flat)
    return save(img, f'slot-{animal}')


def token(animal):
    """Medalha de madeira com o animal (a peça que a criança arrasta)."""
    img = Image.new('RGBA', (SLOT_W, SLOT_H))
    shape(img, WOOD_LIGHT, rrect((0, 0, SLOT_W - 1, SLOT_H - 1), 4))
    centered(img, sprite(animal))
    return save(img, f'token-{animal}')


background()
for name in SLOTS:
    slot(name)
for name in TOKENS:
    token(name)

# Prévia: a cena montada com as peças no lugar inicial.
scene = parts['background'].copy()
for name, x in SLOTS.items():
    scene.alpha_composite(parts[f'slot-{name}'], (x, SLOT_Y))
for name, x in TOKENS.items():
    scene.alpha_composite(parts[f'token-{name}'], (x, TOKEN_Y))
scene.resize((W * 4, H * 4), Image.NEAREST).save(PREVIEW / 'zoo-lock-preview.png')
print('ok', sorted(parts), 'sombras (px da cena):', {n: (x * 2, SLOT_Y * 2) for n, x in SLOTS.items()},
      'medalhas:', {n: (x * 2, TOKEN_Y * 2) for n, x in TOKENS.items()})
