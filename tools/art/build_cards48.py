"""Gera todos os cartões 48×40 e publica no app os que o jogo usa.

Roda os geradores dos blocos (saída em design/assets/cards-48/, em 1×, 2× e 3×, para o
design/mundo-aprender.pen) e copia a versão 1× de cada cartão do app para
assets/images/cards/<nome>.png. O app amplia em tamanhos inteiros (96×80, 144×120).

Só os nomes de PUBLISHED vão para o app; cartões novos (emoções, pedidos, "entregar")
ficam no design até alguma atividade usá-los (aí, acrescente o nome aqui).

Uso, na pasta do projeto:  python tools/art/build_cards48.py
"""
import shutil
from pathlib import Path

import draw_cards48
import draw_comm48
import draw_emotions48
import draw_food48
import draw_gestures48
import draw_hygiene48
import draw_play48
import draw_requests48
import draw_school48

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'design/assets/cards-48'
TARGET = ROOT / 'assets/images/cards'
GENERATORS = (draw_cards48, draw_emotions48, draw_gestures48, draw_requests48, draw_comm48,
              draw_hygiene48, draw_school48, draw_food48, draw_play48)
PUBLISHED = (
    # comunicação e sentimentos
    'ask', 'ball', 'sleep', 'water', 'wave', 'cover-ears', 'point', 'call-adult', 'hello', 'hug', 'hurt',
    'noise', 'pause', 'quiet', 'push', 'stop', 'yes', 'want', 'hourglass', 'hurry', 'rest',
    # higiene e cuidado
    'faucet', 'soap', 'wash-hands', 'rinse', 'gel', 'towel', 'toothbrush', 'shower', 'wash', 'clothes',
    'cap', 'sneakers',
    # escola e materiais
    'backpack', 'board', 'homework', 'pencil', 'colored-pencils', 'pencil-case', 'notebook',
    'materials', 'school', 'raise-hand',
    # comida
    'apple', 'banana', 'bread', 'breakfast', 'snack', 'jar', 'water-bottle',
    # brincar e casa
    'play', 'puzzle', 'videogame', 'car', 'pillow', 'tidy', 'wake-up',
)


def main():
    for generator in GENERATORS:
        generator.main()
    TARGET.mkdir(parents=True, exist_ok=True)
    for name in PUBLISHED:
        shutil.copyfile(SOURCE / f'{name}.png', TARGET / f'{name}.png')
    print(f'{len(PUBLISHED)} cartões publicados em {TARGET}')


if __name__ == '__main__':
    main()
