"""Pistas no corpo para as emoções (cartões-vinheta 48×40).

O rosto sozinho é pequeno: triste e preocupado, por exemplo, mudam só a boca.
Aqui cada emoção é rosto + pose do corpo (ombros caídos, mãos juntas, braços
cruzados...), para a criança reconhecer pelo corpo inteiro. Usado por draw_cards48.py.

Coordenadas: (x, y) é o mesmo canto de `person` (cabeça em cima, pés em y + 24).
"""
import sys
from pathlib import Path

from cardkit48 import SKIN, HAIR, SHIRT, NAVY, WATER, OUTLINE, shape, rect, rrect, body, head, hand, sleeve, put

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'closeup'))
from pixkit import paint  # noqa: E402

# Emoção: (rosto, pose, deslocamento da cabeça). Rótulos para a criança ficam nos dados.
EMOTIONS = {
    'happy': ('smile', 'down', 0),
    'excited': ('open', 'cheer', 0),
    'calm': ('calm', 'down', 0),
    'sad': ('sad', 'slump', 1),          # cabeça baixa, ombros caídos e uma lágrima
    'worried': ('worried', 'clasp', -1),  # ombros encolhidos, mãos juntas no peito
    'surprised': ('surprised', 'open-palms', 0),
    'tired': ('tired', 'yawn', 1),
    'thinking': ('thinking', 'chin', 0),
    'angry': ('angry', 'cross', 0),      # braços cruzados
    'scared': ('scared', 'guard', -1),   # ombros encolhidos, mãos na frente do queixo
    'quiet': ('closed', 'shh', 0),       # olhos fechados, dedo na frente da boca
    'resting': ('closed', 'down', 0),    # descansando, olhos fechados
    'reaching': ('worried', 'reach', 0), # um braço esticado para o alto, sem alcançar
    'waving': ('smile', 'wave', 0),      # acenando com a mão direita
    'waving-left': ('smile', 'wave-left', 0),
    'stop': ('calm', 'palm', 0),         # palma para a frente: "agora não"
    'yes': ('smile', 'thumb', 0),        # joinha
    'me': ('hopeful', 'chest', 0),       # mão no peito: "eu quero"
    'brushing': ('smile', 'chin', 0),    # mão na boca segurando a escova
    'choosing': ('thinking', 'open-palms', 0),  # uma roupa em cada mão
    'raising': ('hopeful', 'reach', 0),  # levantar a mão para falar
    'holding': ('hopeful', 'hold', 0),   # segura algo com as duas mãos na frente do peito
    'stretching': ('closed', 'cheer', 0),  # acordando: olhos fechados e braços para o alto
}


def limb(img, x1, y1, x2, y2, colors, width=3):
    """Braço em diagonal (manga), de (x1, y1) a (x2, y2), com contorno e luz do jogo."""
    cells = set()
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    for i in range(steps + 1):
        cx = round(x1 + (x2 - x1) * i / steps)
        cy = round(y1 + (y2 - y1) * i / steps)
        cells |= {(cx + dx, cy + dy) for dx in range(width) for dy in range(width)}
    paint(img, cells, colors)


def palm(img, x, y, skin, big=False):
    """Mão aberta vista de frente (5×6, ou 7×8 com `big`): dedos marcados com a sombra da pele."""
    w, h = (6, 7) if big else (4, 5)
    shape(img, skin, rrect((x, y, x + w, y + h), 1))
    for fx in range(2, w, 2):  # vãos entre os dedos
        put(img, skin[1], (x + fx, y + 1), (x + fx, y + 2))
    put(img, skin[2], (x + 1, y + 1))


def _arms_down(img, x, y, skin, shirt, drop=0, inset=0):
    for side in (inset, 11 - inset):
        sleeve(img, x + side, y + 12 + drop, x + side + 2, y + 15 + drop, shirt)
        hand(img, x + side, y + 16 + drop, skin)


def _behind(img, x, y, pose, skin, shirt):
    """Partes da pose que ficam atrás da cabeça."""
    if pose == 'down':
        _arms_down(img, x, y, skin, shirt)
    elif pose == 'slump':
        _arms_down(img, x, y, skin, shirt, drop=1, inset=1)
    elif pose == 'cheer':  # os dois braços para o alto, abertos em V
        limb(img, x + 1, y + 12, x - 4, y + 3, shirt)
        limb(img, x + 10, y + 12, x + 15, y + 3, shirt)
        hand(img, x - 5, y, skin)
        hand(img, x + 16, y, skin)
    elif pose == 'clasp':  # braços para o centro, mãos juntas no peito
        sleeve(img, x + 1, y + 12, x + 3, y + 16, shirt)
        sleeve(img, x + 10, y + 12, x + 12, y + 16, shirt)
        shape(img, skin, rrect((x + 4, y + 14, x + 9, y + 17), 1))
        put(img, skin[1], (x + 6, y + 15), (x + 7, y + 16))
    elif pose == 'cross':  # braços cruzados na frente do peito
        shape(img, shirt, rect((x + 1, y + 13, x + 12, y + 16)))
        put(img, shirt[1], *[(x + 3 + i, y + 15) for i in range(8)])
        hand(img, x + 1, y + 13, skin)
        hand(img, x + 10, y + 14, skin)
    elif pose == 'reach':
        _arms_down(img, x, y, skin, shirt)  # o braço direito é coberto pelo esticado
        limb(img, x + 12, y + 13, x + 17, y + 2, shirt)  # por fora da cabeça
        hand(img, x + 18, y - 1, skin)
    elif pose in ('wave', 'wave-left'):
        side = 0 if pose == 'wave' else 11  # o braço que fica caído
        sleeve(img, x + side, y + 12, x + side + 2, y + 15, shirt)
        hand(img, x + side, y + 16, skin)
        if pose == 'wave':
            limb(img, x + 12, y + 13, x + 16, y + 4, shirt)
            palm(img, x + 16, y - 1, skin)
        else:
            limb(img, x + 1, y + 13, x - 3, y + 4, shirt)
            palm(img, x - 5, y - 1, skin)
    elif pose in ('palm', 'thumb', 'chest'):
        sleeve(img, x, y + 12, x + 2, y + 15, shirt)  # braço esquerdo caído
        hand(img, x, y + 16, skin)
    elif pose == 'hold':  # os dois braços dobrados para a frente; o objeto vem por cima
        limb(img, x, y + 13, x + 2, y + 16, shirt)
        limb(img, x + 11, y + 13, x + 9, y + 16, shirt)
    elif pose in ('yawn', 'chin', 'shh'):
        sleeve(img, x, y + 12, x + 2, y + 15, shirt)  # braço esquerdo caído
        hand(img, x, y + 16, skin)


def _front(img, x, y, pose, skin, shirt, face_dy):
    """Partes da pose que ficam na frente do rosto ou ao lado dele."""
    if pose == 'slump':  # uma lágrima embaixo do olho direito (gota de 3 pixels)
        put(img, (255, 255, 255), (x + 10, y + 8 + face_dy))
        put(img, WATER[0], (x + 10, y + 9 + face_dy), (x + 11, y + 9 + face_dy))
        put(img, WATER[1], (x + 10, y + 10 + face_dy))
    elif pose == 'open-palms':  # mãos abertas para os lados, na altura do ombro ("nossa!")
        limb(img, x + 1, y + 13, x - 4, y + 10, shirt)
        limb(img, x + 10, y + 13, x + 15, y + 10, shirt)
        for hx in (x - 6, x + 17):
            shape(img, skin, rect((hx, y + 8, hx + 2, y + 11)))
            put(img, skin[2], (hx + 1, y + 8))
    elif pose == 'yawn':  # mão na frente da boca
        sleeve(img, x + 10, y + 11, x + 12, y + 15, shirt)
        hand(img, x + 6, y + 8 + face_dy, skin)
        put(img, skin[0], (x + 9, y + 10 + face_dy), (x + 10, y + 11 + face_dy))
    elif pose == 'guard':  # as duas mãos levantadas embaixo do queixo, para se proteger
        limb(img, x, y + 14, x + 1, y + 12, shirt)
        limb(img, x + 11, y + 14, x + 10, y + 12, shirt)
        hand(img, x + 1, y + 10, skin)
        hand(img, x + 10, y + 10, skin)
    elif pose == 'shh':  # indicador em pé na frente da boca: silêncio
        limb(img, x + 11, y + 14, x + 9, y + 11, shirt)
        hand(img, x + 7, y + 10 + face_dy, skin)
        put(img, skin[2], (x + 8, y + 7 + face_dy), (x + 8, y + 8 + face_dy), (x + 8, y + 9 + face_dy))
        put(img, OUTLINE, (x + 7, y + 7 + face_dy), (x + 7, y + 8 + face_dy), (x + 9, y + 7 + face_dy),
            (x + 9, y + 8 + face_dy), (x + 8, y + 6 + face_dy))
    elif pose == 'palm':  # mão grande e aberta na frente do peito, palma para quem olha
        limb(img, x + 11, y + 15, x + 9, y + 14, shirt)
        palm(img, x + 4, y + 10, skin, big=True)
    elif pose == 'thumb':  # punho com o polegar para cima, bem grande
        limb(img, x + 11, y + 15, x + 9, y + 15, shirt)
        shape(img, skin, rrect((x + 8, y + 10, x + 10, y + 15), 1))  # polegar, por baixo do punho
        shape(img, skin, rrect((x + 5, y + 13, x + 11, y + 18), 1))
        put(img, skin[1], (x + 6, y + 15), (x + 7, y + 15), (x + 8, y + 15), (x + 6, y + 17), (x + 7, y + 17), (x + 8, y + 17))
    elif pose == 'chest':  # mão no peito
        limb(img, x + 11, y + 13, x + 8, y + 14, shirt)
        hand(img, x + 5, y + 13, skin)
        sleeve(img, x + 11, y + 12, x + 13, y + 15, shirt)
    elif pose == 'chin':  # mão no queixo
        sleeve(img, x + 11, y + 12, x + 13, y + 15, shirt)
        hand(img, x + 10, y + 9, skin)


def figure(img, x, y, emotion, skin=SKIN, hair=HAIR, shirt=SHIRT, pants=NAVY, style='swept'):
    """Pessoa em pé mostrando a emoção com o rosto e com o corpo."""
    face, pose, face_dy = EMOTIONS[emotion]
    body(img, x, y, shirt, pants)
    _behind(img, x, y, pose, skin, shirt)
    head(img, x, y + face_dy, skin, hair, face, False, style)
    _front(img, x, y, pose, skin, shirt, face_dy)
