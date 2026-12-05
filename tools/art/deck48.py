"""Registro e saída dos cartões-vinheta 48×40, comuns a todos os geradores draw_*48.py.

Cada gerador cria um baralho (`DECK = Deck()`), marca cada desenho com
`@DECK.card('nome')` e grava tudo com `DECK.write('cartões do bloco X')`.
As imagens saem em design/assets/cards-48/ em 1×, 2× e 3× (para o design/mundo-aprender.pen);
build_cards48.py copia para o app as que o jogo usa.
"""
from pathlib import Path

from cardkit48 import W, H, Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'design/assets/cards-48'
CARD_SCALES = (1, 2, 3)


def save(img, name, scales=CARD_SCALES):
    """Grava `name.png` e as ampliações (`name@2x.png`...), sem borrar."""
    OUT.mkdir(parents=True, exist_ok=True)
    for scale in scales:
        suffix = '' if scale == 1 else f'@{scale}x'
        img.resize((img.width * scale, img.height * scale), Image.NEAREST).save(OUT / f'{name}{suffix}.png')


class Deck:
    """Cartões de um gerador, na ordem em que foram declarados.

    `prefix` vai antes do nome do arquivo (ex.: 'emotion-' → emotion-happiness.png).
    """

    def __init__(self, prefix=''):
        self.prefix = prefix
        self.cards = {}

    def card(self, name):
        def register(draw):
            self.cards[name] = draw
            return draw
        return register

    def images(self):
        """Desenha todos os cartões: {nome: imagem 48×40}."""
        images = {}
        for name, draw in self.cards.items():
            img = draw()
            assert img.size == (W, H), name
            images[name] = img
        return images

    def write(self, label):
        images = self.images()
        for name, img in images.items():
            save(img, self.prefix + name)
        print(f'{len(images)} {label} em {OUT}')
        return images
