"""Cenários e objetos comuns dos cartões-vinheta (48×40): fundo da janela, sombra no chão,
balão de fala, bola e arquinhos de som. As pessoas ficam em cardkit48.py.
"""
from cardkit48 import (  # noqa: F401
    W, H, Image, shape, ellipse, rect, rrect, rgba, put, OUTLINE, WHITE, RED, BLUE, YELLOW, WOOD,
)

FLOOR = 29  # primeira linha do chão
SHADOW = (80, 64, 134, 64)  # sombra no chão: #504086 a 25%

# Cenários: parede/céu, luz no alto, chão, linha clara do chão, detalhe do chão
SCENES = {
    'bairro': ((222, 240, 246), (236, 248, 250), (170, 206, 170), (206, 230, 198), (128, 170, 140)),
    'casa': ((248, 228, 220), (251, 238, 232), (232, 207, 166), (243, 229, 194), (220, 185, 138)),
    'escola': ((236, 228, 248), (246, 240, 252), (216, 226, 214), (232, 238, 230), (188, 202, 188)),
    'conversa': ((251, 240, 214), (253, 247, 232), (242, 230, 204), (250, 242, 222), (224, 206, 170)),
    'banheiro': ((214, 230, 228), (232, 242, 240), (196, 212, 214), (220, 232, 232), (176, 196, 200)),
    'cozinha': ((242, 230, 204), (250, 242, 222), (226, 214, 190), (240, 230, 210), (210, 196, 168)),
}
TILE_JOINT = (190, 210, 212)  # juntas do azulejo do banheiro (contraste baixo)
BUSH = ((156, 196, 150), (132, 176, 134), (182, 214, 172))
SOFT_LINE = (178, 166, 150)


def scene(kind):
    """Fundo da janela: parede ou céu, chão com linha clara e detalhes discretos."""
    wall, light, ground, edge, detail = SCENES[kind]
    img = Image.new('RGBA', (W, H), rgba(wall))
    img.paste(rgba(light), (0, 0, W, 2))
    img.paste(rgba(ground), (0, FLOOR, W, H))
    img.paste(rgba(edge), (0, FLOOR, W, FLOOR + 1))
    if kind == 'bairro':
        for x0, y0, x1 in ((-4, 22, 12), (30, 23, 52)):  # arbustos ao longe, sem contorno roxo
            shape(img, BUSH, ellipse((x0, y0, x1, FLOOR + 4)), outline=False)
        img.paste(rgba(edge), (0, FLOOR, W, FLOOR + 1))
        for x, y in ((3, 33), (12, 37), (36, 34), (44, 37), (24, 38)):
            put(img, detail, (x, y), (x + 1, y), (x + 1, y - 1))
    elif kind == 'casa':
        img.paste(rgba(WOOD[1]), (0, FLOOR - 2, W, FLOOR))  # rodapé
        img.paste(rgba(WOOD[2]), (0, FLOOR - 2, W, FLOOR - 1))
        for y, joints in ((32, (9, 31)), (35, (20, 42)), (38, (4, 27))):  # tábuas do piso
            img.paste(rgba(detail), (0, y, W, y + 1))
            for x in joints:
                img.paste(rgba(detail), (x, y - 2, x + 1, y))
    elif kind == 'escola':
        img.paste(rgba((196, 184, 222)), (0, FLOOR - 2, W, FLOOR))
        for x in (8, 24, 40):
            img.paste(rgba(detail), (x, FLOOR + 1, x + 1, H))
        img.paste(rgba(detail), (0, 35, W, 36))
    elif kind in ('banheiro', 'cozinha'):  # azulejos grandes de 8 px na parede, piso em lajotas
        joint = TILE_JOINT if kind == 'banheiro' else (230, 214, 182)
        for x in range(7, W, 8):
            img.paste(rgba(joint), (x, 2, x + 1, FLOOR))
        for y in range(9, FLOOR, 8):
            img.paste(rgba(joint), (0, y, W, y + 1))
        for x in (12, 36):
            img.paste(rgba(detail), (x, FLOOR + 1, x + 1, H))
        img.paste(rgba(detail), (0, 35, W, 36))
    else:  # conversa: lajotas grandes
        for x in (12, 36):
            img.paste(rgba(detail), (x, FLOOR + 1, x + 1, H))
        img.paste(rgba(detail), (0, 35, W, 36))
    return img


def ground_shadow(img, cx, y, width):
    """Sombra translúcida no chão, centrada em cx (nunca opaca)."""
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    half = width // 2
    for dx in range(-half, half + 1):
        layer.putpixel((cx + dx, y), SHADOW)
        if abs(dx) < half - 1:
            layer.putpixel((cx + dx, y + 1), SHADOW)
    img.alpha_composite(layer)


def bubble(img, x0, y0, x1, y1, tail='left'):
    """Balão de fala branco com rabinho para baixo (o conteúdo é desenhado depois)."""
    tx = x0 + 3 if tail == 'left' else x1 - 5
    shape(img, WHITE, rrect((x0, y0, x1, y1), 3), rect((tx, y1 - 1, tx + 2, y1 + 3)))
    shape(img, WHITE, rect((tx + 1, y1 - 2, tx + 1, y1)), outline=False)


def beach_ball(img, cx, cy, r):
    """Bola de praia (vermelho, branco e azul) com centro amarelo."""
    cells = shape(img, WHITE, ellipse((cx - r, cy - r, cx + r, cy + r)))
    for (px, py) in cells:
        if img.getpixel((px, py))[:3] == OUTLINE[:3]:
            continue
        third = (px - (cx - r)) * 3 // (2 * r + 1)
        if third == 0:
            img.putpixel((px, py), rgba(RED[0] if px > cx - r + 1 else RED[2]))
        elif third == 2:
            img.putpixel((px, py), rgba(BLUE[1] if px > cx + r - 2 else BLUE[0]))
    put(img, YELLOW[0], (cx, cy), (cx - 1, cy), (cx, cy - 1))
    put(img, (255, 255, 255), (cx - r + 2, cy - r + 2))


def sound_lines(img, x, y, step=1):
    """Três arquinhos de som (sem piscar): `step` 1 para a direita, -1 para a esquerda."""
    for i, (dx, h) in enumerate(((0, 2), (3, 4), (6, 6))):
        cx = x + dx * step
        for dy in range(-h // 2, h // 2 + 1):
            put(img, OUTLINE, (cx + (1 if abs(dy) < h // 2 else 0) * step, y + dy))
