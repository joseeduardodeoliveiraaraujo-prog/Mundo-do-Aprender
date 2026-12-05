"""Pessoas de perfil (cartões-vinheta 48×40), para gestos: apontar, entregar, pegar.

De frente, um braço esticado vira um risco; de lado, a direção do gesto fica clara.
O desenho é feito virado para a direita e espelhado quando a pessoa olha para a
esquerda. Mesma escala da pessoa de frente (cabeça 16×14, pés em y + 24).
"""
from cardkit48 import Image, SKIN, HAIR, SHIRT, NAVY, OUTLINE, INKS, shape, ellipse, rect, rrect, hand, rgba, paste
from poses48 import limb

HEAD_SIDE = [  # virado para a direita: cabelo na nuca, orelha, olho na frente
    '....oooooooo....',
    '..oojjjhhhhhoo..',
    '.ojjhhhhhhhhhho.',
    'ojhhhhhhhhhhhhho',
    'ohhhhhhhhhhhhhho',
    'ohhhhhhhhhHHhhho',
    'ohhhhhhHsssssHo.',
    'ohhhhhHsssssssso',
    'ohhhhHSssskwssso',
    'ohhhhHSSsskkssso',
    '.oHhHossccssssso',
]
MOUTHS_SIDE = {
    'smile': ['..oooSsssssskkSo', '....oSSsssssSSo.'],
    'open': ['..oooSssssskmmSo', '....oSSssssskSo.'],
    'calm': ['..oooSssssssskSo', '....oSSsssssSSo.'],
}
CHIN_SIDE = ['......ooooooo...']
POINT_SIDE = [  # punho com o indicador esticado para a direita
    '.ooo.....',
    'osssooooo',
    'oslslllllo',
    'osSsooooo',
    '.ooo.....',
]
SHOES = ((126, 90, 66), (100, 70, 54), (150, 112, 84))
CANVAS = (30, 36)  # tela da pessoa antes de colar na cena
ORIGIN = (6, 4)    # onde fica o canto (x, y) da pessoa dentro da tela


def side_head(img, x, y, skin, hair, face):
    colors = {'s': skin[0], 'S': skin[1], 'l': skin[2], 'h': hair[0], 'H': hair[1], 'j': hair[2]}
    for dy, row in enumerate(HEAD_SIDE + MOUTHS_SIDE[face] + CHIN_SIDE):
        for dx, char in enumerate(row):
            if char != '.':
                img.putpixel((x - 1 + dx, y - 2 + dy), rgba(colors.get(char) or INKS[char]))


def side_body(img, x, y, shirt, pants, extra=0, stride=False):
    """Tronco mais estreito e sapatos apontando para a frente (direita).

    `extra`: pixels a mais de tronco e pernas (adulto: 4, pés em y + 28).
    `stride`: pernas abertas, correndo.
    """
    feet = y + 22 + extra
    if stride:
        shape(img, pants, rect((x + 1, y + 18, x + 5, y + 22)), rect((x + 8, y + 18, x + 12, y + 22)))
        shape(img, shirt, rrect((x + 3, y + 11, x + 10, y + 19), 2))
        shape(img, SHOES, rect((x - 1, feet, x + 4, feet + 2)), rect((x + 9, feet, x + 14, feet + 2)))
        return
    shape(img, pants, rect((x + 4, y + 18 + extra, x + 9, y + 22 + extra)))
    shape(img, shirt, rrect((x + 3, y + 11, x + 10, y + 19 + extra), 2))
    shape(img, SHOES, rect((x + 3, feet, x + 7, feet + 2)), rect((x + 7, feet, x + 12, feet + 2)))
    img.putpixel((x + 7, feet + 1), OUTLINE)


def _gesture(img, x, y, gesture, skin, shirt):
    """Braço da frente. Devolve o ponto da mão (para pôr um objeto em cima)."""
    if gesture == 'point':  # braço esticado na altura do ombro
        limb(img, x + 5, y + 12, x + 11, y + 12, shirt)
        for dy, row in enumerate(POINT_SIDE):
            for dx, char in enumerate(row):
                if char != '.':
                    img.putpixel((x + 13 + dx, y + 11 + dy), rgba(INKS[char] if char == 'o' else {'s': skin[0], 'S': skin[1], 'l': skin[2]}[char]))
        return (x + 22, y + 13)
    if gesture == 'call':  # mão em concha ao lado da boca, chamando
        limb(img, x + 5, y + 12, x + 11, y + 9, shirt)
        shape(img, skin, rrect((x + 13, y + 5, x + 16, y + 10), 1))
        return (x + 17, y + 7)
    if gesture == 'push':  # os dois braços esticados, palmas para a frente
        limb(img, x + 5, y + 12, x + 13, y + 12, shirt)
        shape(img, skin, rrect((x + 15, y + 9, x + 18, y + 15), 1))
        return (x + 19, y + 12)
    if gesture == 'run':  # braço dobrado para a frente, correndo
        limb(img, x + 5, y + 12, x + 10, y + 15, shirt)
        hand(img, x + 11, y + 13, skin)
        return (x + 12, y + 14)
    if gesture == 'give':  # braço para a frente, palma para cima
        limb(img, x + 5, y + 12, x + 13, y + 15, shirt)
        shape(img, skin, rrect((x + 15, y + 15, x + 20, y + 18), 1))
        return (x + 17, y + 15)
    limb(img, x + 5, y + 12, x + 5, y + 15, shirt)  # 'down': braço caído
    hand(img, x + 5, y + 17, skin)
    return (x + 6, y + 18)


def side_figure(img, x, y, gesture='down', face='smile', facing='right',
                skin=SKIN, hair=HAIR, shirt=SHIRT, pants=NAVY, adult=False, bun=False):
    """Pessoa de perfil colada na cena com o canto em (x, y).

    Criança: pés em y + 24. Adulto (`adult`): 4 px mais alto, pés em y + 28.
    `bun`: coque na nuca (como a Gabi). Devolve o ponto da mão na cena (já espelhado).
    """
    layer = Image.new('RGBA', CANVAS, (0, 0, 0, 0))
    ox, oy = ORIGIN
    side_body(layer, ox, oy, shirt, pants, 4 if adult else 0, stride=gesture == 'run')
    if bun:
        shape(layer, hair, ellipse((ox - 4, oy - 3, ox + 2, oy + 3)))
    side_head(layer, ox, oy, skin, hair, face)
    hx, hy = _gesture(layer, ox, oy, gesture, skin, shirt)
    if facing == 'left':
        layer = layer.transpose(Image.FLIP_LEFT_RIGHT)
        hx = CANVAS[0] - 1 - hx
    # a pessoa espelhada continua com o corpo no mesmo lugar da cena
    px = x - ox if facing == 'right' else x - (CANVAS[0] - ox - 14)
    py = y - oy
    paste(img, layer, px, py)
    return (px + hx, py + hy)
