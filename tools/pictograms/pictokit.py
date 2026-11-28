"""
Peças comuns dos pictogramas (tools/pictograms/): paleta, o Noa (cabeça e
tronco), mãos, estrelas e o fundo redondo. Usado por routine_cards.py e
communication_cards.py.
"""

# Paleta (tons claro → escuro de cada material)
BG = '#e3f2f7'
INK = '#24263a'
SKIN, SKIN_D = '#e8b67a', '#b9824a'
HAIR = '#4a3728'
CHEEK = '#f2a89a'
SHIRT, SHIRT_D = '#8cc9da', '#1d6479'
WHITE, WHITE_D = '#fffaf0', '#9aa3b5'
YELLOW, YELLOW_D = '#f4c25b', '#c98a1f'
GREEN, GREEN_D = '#9ccc8a', '#3a7228'
PURPLE, PURPLE_D = '#c3a8ea', '#6542a1'
CORAL, CORAL_D = '#ef8f7a', '#b4503d'
WOOD, WOOD_D = '#c48a55', '#7d5f3f'
BLUE, BLUE_D = '#7ea6e0', '#2f5d9e'
WATER = '#7cc3dd'

LINE = 'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'


def svg(*parts, bg=BG):
    """Pictograma 80×80 com o círculo de fundo (`bg`: cor do módulo)."""
    body = '\n  '.join(parts)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80">\n  <circle cx="40" cy="40" r="38" fill="{bg}"/>\n  {body}\n</svg>\n'


def head(cx, cy, r=11, eyes='open', mouth='smile'):
    """Cabeça do Noa: rosto, cabelo castanho, olhos e boca."""
    s = r / 11
    e = 3.6 * s  # distância dos olhos ao centro
    parts = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}" stroke="{SKIN_D}" {LINE}/>',
        # cabelo: calota por cima com uma franja
        f'<path d="M{cx - r - 0.5} {cy - 1 * s}a{r + 0.5} {r + 0.5} 0 0 1 {2 * r + 1} 0c-3 -1 -5 -3 -6 -6c-3 3 -9 5 -{2 * r - 5} 6z" fill="{HAIR}"/>',
        f'<circle cx="{cx - e - 1.2 * s}" cy="{cy + 3.4 * s}" r="{1.8 * s}" fill="{CHEEK}"/>',
        f'<circle cx="{cx + e + 1.2 * s}" cy="{cy + 3.4 * s}" r="{1.8 * s}" fill="{CHEEK}"/>',
    ]
    if eyes == 'open':
        parts += [f'<circle cx="{cx - e}" cy="{cy + 0.6 * s}" r="{1.5 * s}" fill="{INK}"/>',
                  f'<circle cx="{cx + e}" cy="{cy + 0.6 * s}" r="{1.5 * s}" fill="{INK}"/>']
    else:  # fechados, tranquilos
        parts += [f'<path d="M{cx - e - 2 * s} {cy + 0.6 * s}q{2 * s} {2 * s} {4 * s} 0M{cx + e - 2 * s} {cy + 0.6 * s}q{2 * s} {2 * s} {4 * s} 0" fill="none" stroke="{INK}" stroke-width="{1.4 * s}" stroke-linecap="round"/>']
    if mouth == 'smile':
        parts.append(f'<path d="M{cx - 3 * s} {cy + 5 * s}q{3 * s} {3 * s} {6 * s} 0" fill="none" stroke="{INK}" stroke-width="{1.4 * s}" stroke-linecap="round"/>')
    elif mouth == 'flat':  # calmo, sem sorrir
        parts.append(f'<path d="M{cx - 2.5 * s} {cy + 6 * s}h{5 * s}" stroke="{INK}" stroke-width="{1.4 * s}" stroke-linecap="round"/>')
    elif mouth == 'teeth':
        parts.append(f'<path d="M{cx - 4 * s} {cy + 4.4 * s}h{8 * s}q-{1 * s} {4.6 * s} -{4 * s} {4.6 * s}t-{4 * s} -{4.6 * s}z" fill="{WHITE}" stroke="{INK}" stroke-width="{1.2 * s}" stroke-linejoin="round"/>')
    return ''.join(parts)


def body(cx, top, w=20, h=16, color=SHIRT, dark=SHIRT_D):
    """Tronco (camiseta) do Noa, de `top` para baixo."""
    return f'<path d="M{cx - w / 2} {top + h}v-{h - 6}q0 -6 6 -6h{w - 12}q6 0 6 6v{h - 6}z" fill="{color}" stroke="{dark}" {LINE}/>'


ADULT_SKIN, ADULT_SKIN_D, ADULT_HAIR = '#b77a4a', '#7d4f2c', '#2b1d16'


def adult_head(cx, cy, r=11):
    """Cabeça de um adulto (como a Gabi): cabelo escuro preso num coque, sorriso calmo."""
    s = r / 11
    return (f'<circle cx="{cx}" cy="{cy - r - 1}" r="{4.5 * s}" fill="{ADULT_HAIR}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ADULT_SKIN}" stroke="{ADULT_SKIN_D}" {LINE}/>'
            f'<path d="M{cx - r - 0.5} {cy}a{r + 0.5} {r + 0.5} 0 0 1 {2 * r + 1} 0q-{r} -6 -{2 * r + 1} 0z" fill="{ADULT_HAIR}"/>'
            f'<circle cx="{cx - 3.6 * s}" cy="{cy + 1.5 * s}" r="{1.5 * s}" fill="{INK}"/><circle cx="{cx + 3.6 * s}" cy="{cy + 1.5 * s}" r="{1.5 * s}" fill="{INK}"/>'
            f'<path d="M{cx - 3 * s} {cy + 5.5 * s}q{3 * s} {2.5 * s} {6 * s} 0" fill="none" stroke="{INK}" stroke-width="{1.4 * s}" stroke-linecap="round"/>')


def stars(*points):
    return ''.join(f'<path d="M{x} {y - 3}l1 2 2 1 -2 1 -1 2 -1 -2 -2 -1 2 -1z" fill="{YELLOW}"/>' for x, y in points)


def open_hand(x, y, scale=1, angle=0):
    """Mão aberta, palma para a frente, dedos para cima; (x, y) = base da palma."""
    fingers = ''.join(
        f'<rect x="{fx}" y="{-14 - h + 3}" width="4.4" height="{h}" rx="2.2" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>'
        for fx, h in ((-9, 11), (-4.4, 13), (0.2, 12.5), (4.8, 10)))
    thumb = f'<rect x="-17" y="-11" width="12" height="4.6" rx="2.3" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5" transform="rotate(-40 -9 -9)"/>'
    palm = f'<rect x="-9.5" y="-15" width="19" height="16" rx="6" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) rotate({angle}) scale({scale})">{fingers}{thumb}{palm}</g>'


def pointing_hand(x, y, scale=1, sleeve=SHIRT, sleeve_d=SHIRT_D):
    """Mão fechada com o indicador apontando para a direita; (x, y) = meio do punho."""
    return (f'<g transform="translate({x} {y}) scale({scale})">'
            f'<rect x="-20" y="-8" width="12" height="16" rx="3" fill="{sleeve}" stroke="{sleeve_d}" stroke-width="1.5"/>'
            f'<rect x="2" y="-7" width="20" height="5" rx="2.5" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>'
            f'<rect x="-10" y="-7" width="17" height="15" rx="6" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>'
            f'<path d="M-1 -1h8M-1 3h7" stroke="{SKIN_D}" stroke-width="1.2" stroke-linecap="round"/>'
            f'<rect x="-6" y="-11" width="10" height="4.4" rx="2.2" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5" transform="rotate(12 -1 -9)"/>'
            '</g>')


def question_mark(x, y, color, size=1):
    """Ponto de interrogação desenhado (sem fonte)."""
    return (f'<g transform="translate({x} {y}) scale({size})"><path d="M-3.5 -4.5a3.6 3.6 0 1 1 5 3.3q-1.5 .8 -1.5 2.7" fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<circle cx="0" cy="5" r="1.4" fill="{color}"/></g>')
