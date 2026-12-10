"""Cenas das missões de pistas do Davi (cartões-vinheta 48×40, módulo de emoções).

Cada cena tem 3 partes bem separadas, uma por pista (`AREAS`, as mesmas `area` de
js/data/emotions.js): no jogo, cada parte fica coberta por uma tampa até o Noa achar a
lupa daquela pista. Mesmo estilo dos outros cartões 48×40 (cardkit48.py, scenes48.py).

Saem em assets/images/emotions/scenes/<id>.png (1×, usado pelo jogo) e em
design/assets/cards-48/scene-<id>.png (1×, 2× e 3×, para o .pen).

Uso, na pasta do projeto:  py tools/art/draw_investigate48.py [prévia.png]
  A prévia mostra cada cena e, ao lado, as tampas sobre as partes; o terminal mostra as
  áreas em % para copiar para os dados.
"""
import sys
from pathlib import Path

from PIL import ImageDraw
from cardkit48 import (
    Image, shape, ellipse, rect, rrect, put, head, PURPLE, YELLOW, GREEN, RED, BLUE, CORAL, WOOD, WHITE,
    OUTLINE, rgba, W, H,
)
from scenes48 import scene, ground_shadow, sound_lines, FLOOR
from poses48 import figure, paint
from deck48 import Deck
from cast48 import CAIO

ROOT = Path(__file__).resolve().parents[2]
APP_OUT = ROOT / 'assets/images/emotions/scenes'
DECK = Deck('scene-')

# Partes de cada cena, em pixels (x0, y0, x1, y1), x1/y1 exclusivos, na ordem das pistas dos dados.
AREAS = {
    'lost-toy': [(3, 11, 22, 40), (26, 19, 48, 40), (28, 0, 48, 19)],        # Marina, caixa, lugar do ursinho
    'loud-noise': [(0, 0, 14, 17), (33, 0, 48, 30), (14, 10, 33, 40)],       # janela, barulho, Tom
    'surprise-party': [(0, 0, 48, 11), (24, 11, 48, 40), (0, 11, 24, 40)],   # enfeites, amigos, Nina
    'calm-music': [(0, 9, 19, 40), (19, 0, 48, 17), (19, 17, 48, 40)],      # Pedro, notas, sofá
}

MARINA_HAIR = ((60, 42, 40), (44, 30, 32), (92, 66, 60))
MARINA_SKIN = ((198, 134, 86), (170, 108, 70), (220, 162, 116))
MARINA = {'skin': MARINA_SKIN, 'hair': MARINA_HAIR, 'shirt': YELLOW}
TOM_HAIR = ((176, 104, 66), (146, 80, 52), (204, 136, 92))
TOM = {'hair': TOM_HAIR, 'shirt': GREEN}
NINA_HAIR = ((236, 196, 98), (206, 160, 70), (250, 224, 150))
NINA_SKIN = ((240, 196, 160), (214, 164, 128), (250, 218, 188))
NINA = {'skin': NINA_SKIN, 'hair': NINA_HAIR, 'shirt': CORAL}
FRIEND = {'skin': ((150, 100, 70), (124, 80, 58), (176, 126, 92)), 'hair': ((40, 32, 40), (28, 22, 30), (70, 58, 66)),
          'shirt': BLUE}
PEDRO_HAIR = ((52, 40, 46), (38, 30, 36), (80, 66, 72))
PEDRO_SKIN = ((214, 160, 118), (186, 132, 96), (230, 184, 144))
SOFA = ((150, 190, 140), (120, 160, 116), (182, 214, 170))

MISSING = (150, 136, 150)          # contorno tracejado do que sumiu (contraste baixo, sem cor forte)
BOX_INSIDE = (92, 70, 118)
GHOST = (255, 255, 255, 110)       # dentro do contorno do que sumiu: mais claro que a parede
NIGHT = ((150, 156, 198), (166, 172, 212), (128, 116, 142), (146, 134, 160), (112, 100, 126))
MOON = ((250, 236, 180), (236, 214, 150), (255, 248, 214))
NIGHT_SKY = (78, 84, 136)
LETTERS = {  # 3×5
    'B': ['xx.', 'x.x', 'xx.', 'x.x', 'xx.'], 'U': ['x.x', 'x.x', 'x.x', 'x.x', 'xxx'],
    'M': ['x...x', 'xx.xx', 'x.x.x', 'x...x', 'x...x'],
}
NOTE = ['..xx', '..xo', '..x.', 'xxx.', 'xxx.']  # colcheia 4×5


def long_hair(img, x, y, hair):
    """Cabelo comprido caindo dos dois lados do rosto, até os ombros (canto da cabeça em x, y)."""
    shape(img, hair, rect((x - 2, y + 2, x + 1, y + 15)), rect((x + 12, y + 2, x + 15, y + 15)))


def cells_of(draw_fn):
    """Pixels de uma forma desenhada numa máscara."""
    m = Image.new('1', (W, H), 0)
    draw_fn(ImageDraw.Draw(m))
    return {(x, y) for y in range(H) for x in range(W) if m.getpixel((x, y))}


def outline_of(draw_fn):
    """Pixels da borda de uma forma."""
    cells = cells_of(draw_fn)
    return {(x, y) for (x, y) in cells
            if any((x + dx, y + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))}


def dotted(img, cells):
    """Contorno tracejado (2 pixels sim, 1 não): o objeto que não está mais ali."""
    for p in cells:
        if (p[0] + p[1]) % 3 != 0:
            put(img, MISSING, p)


def glyphs(img, x, y, text, color=OUTLINE):
    """Letras de 5 px de altura, com 1 px entre elas."""
    for char in text:
        rows = LETTERS[char]
        for dy, row in enumerate(rows):
            for dx, c in enumerate(row):
                if c == 'x':
                    put(img, color, (x + dx, y + dy))
        x += len(rows[0]) + 1


def note(img, x, y, color):
    for dy, row in enumerate(NOTE):
        for dx, c in enumerate(row):
            if c in 'xo':
                put(img, color if c == 'x' else OUTLINE, (x + dx, y + dy))


def night_room():
    """Quarto à noite: parede azulada, luz baixa, piso de madeira escuro."""
    wall, light, ground, edge, detail = NIGHT
    img = Image.new('RGBA', (W, H), rgba(wall))
    img.paste(rgba(light), (0, 0, W, 2))
    img.paste(rgba(ground), (0, FLOOR, W, H))
    img.paste(rgba(edge), (0, FLOOR, W, FLOOR + 1))
    for y in (33, 37):
        img.paste(rgba(detail), (0, y, W, y + 1))
    return img


@DECK.card('lost-toy')
def lost_toy():
    """O brinquedo perdido: Marina olha a caixa vazia; em cima, o ursinho em tracejado e um "?"."""
    img = scene('casa')
    # 1. Marina (à esquerda), olhando para a caixa, com a boca reta
    ground_shadow(img, 13, 38, 14)
    long_hair(img, 6, 13, MARINA_HAIR)
    figure(img, 6, 13, 'calm', **MARINA)
    head(img, 6, 13, MARINA_SKIN, MARINA_HAIR, 'glum')
    # 2. Caixa de brinquedos aberta e vazia (embaixo, à direita): tampa em pé atrás, dentro escuro
    ground_shadow(img, 36, 38, 18)
    shape(img, PURPLE, rect((29, 19, 42, 25)))
    shape(img, PURPLE, rect((27, 24, 44, 37)))
    img.paste(rgba(BOX_INSIDE), (29, 26, 43, 29))
    put(img, OUTLINE, *[(x, 29) for x in range(28, 44)])
    # 3. Lugar do ursinho (no alto, à direita): sombra clara, contorno tracejado e um "?"
    bear = lambda d: (d.ellipse((30, 1, 34, 5), fill=1), d.ellipse((39, 1, 43, 5), fill=1),
                      d.ellipse((31, 3, 42, 12), fill=1), d.ellipse((32, 11, 41, 18), fill=1),
                      d.ellipse((29, 12, 33, 16), fill=1), d.ellipse((40, 12, 44, 16), fill=1))
    ghost = Image.new('RGBA', img.size)
    for p in cells_of(bear):
        ghost.putpixel(p, GHOST)
    img.alpha_composite(ghost)
    dotted(img, outline_of(bear))
    put(img, MISSING, (34, 7), (39, 7), (36, 9), (37, 9))
    for p in ((44, 2), (45, 2), (46, 3), (46, 4), (45, 5), (44, 6), (44, 7), (44, 9)):
        put(img, OUTLINE, p)
    return img


@DECK.card('loud-noise')
def loud_noise():
    """O barulho da noite: lua na janela, BUM perto da porta e Tom sentado na cama, assustado."""
    img = night_room()
    # 1. Janela com a lua (no alto, à esquerda)
    shape(img, WOOD, rect((2, 3, 13, 14)))
    img.paste(rgba(NIGHT_SKY), (4, 5, 12, 13))
    shape(img, MOON, ellipse((5, 6, 9, 10)), outline=False)
    img.paste(rgba(NIGHT_SKY), (7, 5, 10, 9))   # lua minguante
    put(img, (255, 255, 255), (10, 11), (5, 12))
    put(img, OUTLINE, *[(8, y) for y in range(4, 14)])  # caixilho no meio
    # 2. A porta e o barulho (à direita): ondas e a palavra BUM
    shape(img, WOOD, rect((38, 10, 47, FLOOR)))
    put(img, OUTLINE, (40, 19), (40, 20))           # maçaneta
    glyphs(img, 35, 2, 'BUM')
    sound_lines(img, 36, 18, step=-1)
    sound_lines(img, 36, 25, step=-1)
    # 3. Tom sentado na cama, encolhido (no meio)
    shape(img, WOOD, rect((15, 19, 17, 37)))         # cabeceira
    shape(img, WHITE, rrect((17, 25, 22, 29), 1))    # travesseiro
    figure(img, 19, 13, 'scared', **TOM)
    shape(img, BLUE, rect((15, 28, 32, 37)))         # cobertor por cima das pernas
    shape(img, WOOD, rect((15, 36, 32, 38)))         # pé da cama
    return img


@DECK.card('surprise-party')
def surprise_party():
    """A festa surpresa: bandeirinhas e balões no alto, Nina surpresa e dois amigos animados."""
    img = scene('casa')
    # 1. Enfeites (no alto): varal de bandeirinhas e balões nos cantos
    put(img, OUTLINE, *[(x, 2 + (x % 12 in (5, 6))) for x in range(0, W)])
    for i, x in enumerate(range(2, W - 3, 6)):
        colors = (RED, YELLOW, BLUE, GREEN)[i % 4]
        shape(img, colors, lambda d, x=x: d.polygon([(x, 3), (x + 4, 3), (x + 2, 8)], fill=1))
    for cx, colors in ((3, RED), (44, PURPLE)):
        shape(img, colors, ellipse((cx - 3, 2, cx + 3, 9)))
    # 3. Nina (à esquerda), surpresa, com as mãos abertas
    ground_shadow(img, 12, 38, 14)
    long_hair(img, 5, 14, NINA_HAIR)
    figure(img, 5, 14, 'surprised', **NINA)
    # 2. Os amigos (à direita), sorrindo: um atrás, outro na frente
    ground_shadow(img, 40, 38, 14)
    figure(img, 34, 14, 'happy', **FRIEND, style='short')
    ground_shadow(img, 32, 38, 14)
    figure(img, 25, 14, 'happy', **CAIO, style='short')
    return img


@DECK.card('calm-music')
def calm_music():
    """A música de Pedro: deitado no sofá, de fones, olhos fechados; notas no alto."""
    img = scene('casa')
    # 3. Sofá (encosto, assento e braços)
    shape(img, SOFA, rrect((4, 18, 45, 30), 2))
    shape(img, SOFA, rect((3, 29, 46, 36)))
    shape(img, SOFA, rrect((1, 23, 6, 37), 1), rrect((43, 23, 47, 37), 1))
    shape(img, WOOD, rect((4, 37, 6, 38)), rect((42, 37, 44, 38)))
    # corpo deitado: camiseta, calça e meias
    shape(img, RED, rrect((18, 24, 31, 30), 2))
    shape(img, ((70, 100, 150), (52, 76, 120), (100, 130, 180)), rect((31, 25, 39, 29)))
    shape(img, WHITE, rect((39, 25, 42, 29)))
    # 1. Pedro: cabeça no braço do sofá, olhos fechados, com fones
    head(img, 4, 15, PEDRO_SKIN, PEDRO_HAIR, 'closed', style='short')
    band = cells_of(lambda d: d.ellipse((1, 10, 20, 34), fill=1)) - cells_of(lambda d: d.ellipse((3, 12, 18, 32), fill=1))
    paint(img, {p for p in band if p[1] <= 19}, ((90, 90, 110), (70, 70, 90), (120, 120, 140)))   # arco dos fones
    shape(img, RED, rrect((1, 17, 4, 23), 1), rrect((17, 17, 20, 23), 1))               # conchas
    # 2. Notas musicais (no alto, à direita)
    for x, y, color in ((24, 9, BLUE[0]), (31, 4, PURPLE[1]), (38, 8, BLUE[0]), (43, 2, PURPLE[1])):
        note(img, x, y, color)
    return img


def percent(box):
    x0, y0, x1, y1 = box
    r = lambda v, total: round(v * 100 / total, 2)
    return {'x': r(x0, W), 'y': r(y0, H), 'w': r(x1 - x0, W), 'h': r(y1 - y0, H)}


def preview(images, path):
    """Folha de conferência: cada cena e, ao lado, as tampas (contorno colorido por parte)."""
    scale, gap = 6, 12
    sheet = Image.new('RGBA', (2 * W * scale + 3 * gap, len(images) * (H * scale + gap) + gap), (240, 236, 228, 255))
    for row, (name, img) in enumerate(images.items()):
        y = gap + row * (H * scale + gap)
        big = img.resize((W * scale, H * scale), Image.NEAREST)
        sheet.alpha_composite(big, (gap, y))
        covered = big.copy()
        d = ImageDraw.Draw(covered)
        for i, (x0, y0, x1, y1) in enumerate(AREAS[name]):
            d.rectangle((x0 * scale, y0 * scale, x1 * scale - 1, y1 * scale - 1), fill=(236, 222, 196, 230),
                        outline=((214, 94, 86), (70, 130, 200), (90, 160, 90))[i], width=4)
            d.text((x0 * scale + 8, y0 * scale + 6), str(i + 1), fill=OUTLINE)
        sheet.alpha_composite(covered, (2 * gap + W * scale, y))
    sheet.save(path)


if __name__ == '__main__':
    images = DECK.write('cenas de investigar')
    APP_OUT.mkdir(parents=True, exist_ok=True)
    for name, img in images.items():
        img.save(APP_OUT / f'{name}.png')
        print(name, [percent(box) for box in AREAS[name]])
    if len(sys.argv) > 1:
        preview(images, sys.argv[1])
