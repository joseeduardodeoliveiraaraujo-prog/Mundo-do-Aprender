"""Peças próprias do atlas desenhadas em código (16×16, paleta do Sprout Lands).

Usado por build_atlas.py. Mesmas regras das cenas de perto (tools/closeup/pixkit.py):
contorno #6b4b5b por dentro da forma, luz em cima/esquerda, sombra embaixo/direita,
3 tons por material. Tamanho igual ao das peças antigas (o espaço no mapa não muda).

Prévia ampliada:  python tools/atlas/own_art.py <arquivo.png>
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'closeup'))
from pixkit import Image, ImageDraw, shape, rect, rrect, ellipse, rgba, OUTLINE, WHITE  # noqa: E402

T = 16
SHELL = ((150, 188, 112), (112, 150, 92), (190, 218, 150))
SKIN_GREEN = ((200, 214, 150), (166, 184, 120), (222, 232, 180))
DUCK = ((243, 237, 242), (213, 205, 222), (255, 255, 255))
ORANGE = ((240, 164, 88), (214, 128, 72), (250, 196, 130))
BLUE = ((150, 190, 222), (110, 150, 190), (196, 222, 240))
WOOD = ((196, 154, 108), (170, 121, 89), (220, 185, 138))
SCREEN = ((96, 112, 146), (74, 86, 120), (140, 160, 190))
FRAME = ((190, 196, 210), (150, 158, 176), (222, 226, 236))
EYE = OUTLINE


def canvas():
    return Image.new('RGBA', (T, T))


def turtle(gesture=False):
    """Tartaruga; `gesture`: cabeça recolhida para dentro do casco (quadro 'turtleIdle')."""
    img = canvas()
    hx = -2 if gesture else 0
    shape(img, SKIN_GREEN, rect((3, 12, 5, 14)), rect((10, 12, 12, 14)))  # patas
    shape(img, SKIN_GREEN, ellipse((11 + hx, 7, 15 + hx, 11)))             # cabeça
    shape(img, SHELL, ellipse((1, 5, 13, 13)))                             # casco
    d = ImageDraw.Draw(img)
    d.line([(4, 9), (10, 9)], fill=rgba(SHELL[1]))
    d.line([(7, 6), (7, 9)], fill=rgba(SHELL[1]))                          # desenho do casco
    if not gesture:
        d.point((13, 8), fill=EYE)
    return img


FISH = ((250, 144, 58), (222, 104, 46), (255, 190, 100))
FIN = ((236, 110, 52), (204, 80, 44), (250, 154, 84))
LIP = (214, 84, 112, 255)
RIVER = (155, 212, 195)          # cor da água do rio (atlas: 'water')
RIPPLE = (226, 246, 240, 255)    # reflexo da superfície


def fish(gesture=False):
    """Peixinho dourado debaixo da água: escamas, nadadeira, rabo em leque e lábio rosado.

    Fica um pouco transparente e puxado para a cor do rio, com dois reflexos da superfície
    por cima (assim parece estar dentro da água). `gesture`: rabo abanando ('fishIdle').
    """
    img = canvas()
    tail = ([(10, 6), (14, 0), (15, 4), (14, 7), (15, 10), (14, 12), (10, 10)] if gesture
            else [(10, 6), (15, 2), (15, 6), (14, 8), (15, 10), (15, 14), (10, 10)])
    shape(img, FIN, lambda d: d.polygon(tail, fill=1))                      # rabo
    shape(img, FIN, lambda d: d.polygon([(4, 4), (7, 1), (10, 4)], fill=1)) # nadadeira de cima
    shape(img, FISH, ellipse((1, 3, 12, 12)))                               # corpo
    d = ImageDraw.Draw(img)
    for x, y in ((6, 6), (8, 6), (7, 8), (9, 8), (6, 10), (8, 10), (10, 7)):  # escamas
        d.point((x, y), fill=rgba(FISH[2]))
    d.point((3, 6), fill=EYE)
    d.point((1, 7), fill=LIP)
    d.point((1, 8), fill=LIP)
    d.point((5, 9), fill=rgba(FISH[1]))                                     # guelra
    # debaixo da água: mistura com a cor do rio e um pouco de transparência
    for y in range(T):
        for x in range(T):
            r, g, b, a = img.getpixel((x, y))
            if a:
                img.putpixel((x, y), (round(r * 0.85 + RIVER[0] * 0.15), round(g * 0.85 + RIVER[1] * 0.15),
                                      round(b * 0.85 + RIVER[2] * 0.15), 232))
    d.line([(2, 5), (5, 5)], fill=RIPPLE)                                   # reflexos da superfície
    d.line([(8, 10), (11, 10)], fill=RIPPLE)
    return img


MONKEY = ((178, 96, 54), (144, 72, 44), (208, 128, 76))
MONKEY_FACE = ((246, 214, 170), (226, 186, 140), (255, 232, 196))
MONKEY_NOSE = (204, 128, 112, 255)


def monkey(gesture=False):
    """Macaco sentado de frente (18×16, do tamanho dos outros animais pequenos): rosto claro,
    orelhas redondas, pés claros e cauda enrolada. `gesture`: ponta da cauda enrolando ('monkeyIdle')."""
    img = Image.new('RGBA', (18, 16))
    tail = ([(9, 14), (13, 14), (15, 11), (16, 7), (14, 5), (13, 7)] if gesture
            else [(9, 14), (13, 14), (16, 12), (16, 9), (14, 8), (14, 10)])
    shape(img, MONKEY, lambda d: d.line(tail, fill=1, width=3, joint='curve'))   # cauda
    shape(img, MONKEY, ellipse((3, 8, 11, 15)))                                # corpo
    shape(img, MONKEY_FACE, rrect((2, 13, 5, 15), 1), rrect((9, 13, 12, 15), 1))  # pés
    shape(img, MONKEY, ellipse((0, 3, 3, 7)), ellipse((11, 3, 14, 7)))         # orelhas
    shape(img, MONKEY, ellipse((1, 0, 13, 10)))                                # cabeça
    shape(img, MONKEY_FACE, ellipse((3, 3, 7, 7)), ellipse((7, 3, 11, 7)), ellipse((4, 4, 10, 9)), outline=False)  # rosto
    d = ImageDraw.Draw(img)
    d.point((5, 5), fill=EYE)
    d.point((9, 5), fill=EYE)                                                  # olhos
    d.point((7, 7), fill=MONKEY_NOSE)                                          # nariz
    d.line([(6, 8), (8, 8)], fill=EYE)                                         # sorriso
    d.point((7, 11), fill=rgba(MONKEY_FACE[1]))                                # barriga
    return img


def duck(gesture=False):
    """Pato; `gesture`: cabeça abaixada, bicando (quadro 'duckIdle')."""
    img = canvas()
    hy = 2 if gesture else 0
    shape(img, ORANGE, rect((6, 13, 7, 15)), rect((9, 13, 10, 15)))       # patas
    shape(img, DUCK, ellipse((2, 7, 13, 14)))                              # corpo
    shape(img, DUCK, ellipse((7, 1 + hy, 13, 8 + hy)))                     # cabeça
    shape(img, ORANGE, rrect((12, 4 + hy, 15, 6 + hy), 1))                 # bico
    d = ImageDraw.Draw(img)
    d.line([(5, 10), (9, 10)], fill=rgba(DUCK[1]))                         # asa
    d.point((10, 3 + hy), fill=EYE)
    return img


def tv():
    img = canvas()
    shape(img, WOOD, rect((1, 10, 14, 15)))                                # móvel
    d = ImageDraw.Draw(img)
    d.line([(2, 12), (13, 12)], fill=rgba(WOOD[1]))
    shape(img, FRAME, rrect((2, 1, 13, 10), 1))                            # televisão
    shape(img, SCREEN, rect((4, 3, 11, 8)), outline=False)                 # tela
    d.line([(5, 7), (8, 4)], fill=rgba(SCREEN[2]))                         # reflexo
    return img


def sofa():
    img = canvas()
    shape(img, BLUE, rrect((2, 2, 13, 9), 2))                              # encosto
    shape(img, BLUE, rect((2, 8, 13, 13)))                                 # assento
    shape(img, BLUE, rrect((0, 5, 3, 14), 1), rrect((12, 5, 15, 14), 1))  # braços
    d = ImageDraw.Draw(img)
    d.line([(7, 9), (7, 12)], fill=rgba(BLUE[1]))                          # almofadas
    d.rectangle((1, 15, 2, 15), fill=OUTLINE)
    d.rectangle((13, 15, 14, 15), fill=OUTLINE)                            # pés
    return img


BLACK = (0, 0, 0, 255)


def mark_todo_hc():
    """Balão "!" para o alto contraste: contorno preto de 2 px, fundo branco, "!" preto."""
    img = canvas()
    d = ImageDraw.Draw(img)
    d.rectangle((2, 0, 13, 12), fill=BLACK)
    d.rectangle((4, 2, 11, 10), fill=WHITE)
    d.polygon([(5, 12), (9, 12), (5, 15)], fill=BLACK)          # rabinho do balão
    d.rectangle((7, 3, 8, 7), fill=BLACK)
    d.rectangle((7, 9, 8, 9), fill=BLACK)                       # "!"
    return img


def mark_done_hc():
    """Estrela para o alto contraste: contorno preto grosso, amarelo forte."""
    img = canvas()
    star = [(8, 0), (10, 5), (15, 5), (11, 9), (13, 15), (8, 11), (3, 15), (5, 9), (1, 5), (6, 5)]
    d = ImageDraw.Draw(img)
    d.polygon(star, fill=BLACK)
    inner = [(8, 3), (9, 7), (12, 7), (10, 9), (11, 12), (8, 10), (5, 12), (6, 9), (4, 7), (7, 7)]
    d.polygon(inner, fill=(255, 214, 0, 255))
    return img


PIECES = {'monkey': monkey, 'monkeyIdle': lambda: monkey(True), 'fish': fish, 'fishIdle': lambda: fish(True), 'turtle': turtle, 'turtleIdle': lambda: turtle(True), 'duckIdle': lambda: duck(True), 'duck': duck, 'tv': tv, 'sofa': sofa,
          'markTodoHc': mark_todo_hc, 'markDoneHc': mark_done_hc}


def draw_all():
    return {name: fn() for name, fn in PIECES.items()}


if __name__ == '__main__':
    art = draw_all()
    sheet = Image.new('RGBA', (len(art) * 20, 20), (150, 190, 120, 255))
    for i, im in enumerate(art.values()):
        sheet.alpha_composite(im, (i * 20 + 2, 2))
    sheet.resize((sheet.width * 6, sheet.height * 6), Image.NEAREST).save(sys.argv[1])
    print('ok', list(art))
