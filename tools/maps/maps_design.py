# Desenho dos mapas (executado por build_maps.py).
import random

ROOM_LEGEND = {
    '#': {'room': True, 'solid': True},
    'w': {'room': True, 'solid': True, 'tile': 'roomWindow'},
    'E': {'room': True, 'tile': 'door'},
    '.': {'floor': 'floorWood'},
    '_': {'floor': 'bathFloor'},
    'k': {'floor': 'floorKitchen'},
}

def room(cols, rows, windows=(), door=None, extra=None):
    g = []
    for y in range(rows):
        line = ''
        for x in range(cols):
            edge = y in (0, rows - 1) or x in (0, cols - 1)
            ch = '#' if edge else '.'
            if y == 0 and x in windows: ch = 'w'
            if y == rows - 1 and x == door: ch = 'E'
            if extra and (x, y) in extra: ch = extra[(x, y)]
            line += ch
        g.append(line)
    return g

# =====================================================================
# Casa do Noa (16 × 11): quarto à esquerda, banheiro no meio, cozinha e sala à direita
# =====================================================================
bath = {(x, y): '_' for x in range(6, 10) for y in range(1, 4)}
kitchen = {(x, y): 'k' for x in range(10, 15) for y in range(1, 5)}
house = {
    'id': 'house', 'name': 'Casa do Noa', 'background': '#5c4452',
    'welcome': 'Estou em casa. Os balões mostram onde tem desafio.',
    'ground': room(16, 11, windows=(3, 11), door=8, extra={**bath, **kitchen}),
    'legend': ROOM_LEGEND,
    'objects': [
        {'art': 'painting0', 'x': 1, 'y': 0, 'solid': 'none'},
        {'art': 'painting2', 'x': 13, 'y': 0, 'solid': 'none'},
        {'art': 'wallClock', 'x': 8, 'y': 0, 'solid': 'none'},
        {'art': 'cabinet', 'x': 2, 'y': 1},
        {'art': 'drawers', 'x': 4, 'y': 1},
        {'art': 'plantPot', 'x': 5, 'y': 1},
        {'art': 'rugWideBlue', 'x': 2, 'y': 4, 'solid': 'none'},
        # banheiro: vaso sanitário e banheira ao lado da pia; cozinha: bancada e fogão embaixo da janela
        {'art': 'toilet', 'x': 6, 'y': 1}, {'art': 'bathtub', 'x': 8, 'y': 1},
        {'art': 'kitchenCounter', 'x': 10, 'y': 1}, {'art': 'stove', 'x': 11, 'y': 1}, {'art': 'kitchenCounter', 'x': 12, 'y': 1},
        {'art': 'cabinet', 'x': 14, 'y': 1},
        {'art': 'chairLeft', 'x': 11, 'y': 3},
        {'art': 'chairRight', 'x': 13, 'y': 3},
        {'art': 'tv', 'x': 12, 'y': 6},
        {'art': 'rugWidePink', 'x': 11, 'y': 7, 'solid': 'none'},
        {'art': 'lampGreen', 'x': 14, 'y': 8},
        {'art': 'rugGreen', 'x': 8, 'y': 8, 'solid': 'none'},
        # canto de estudo no meio da casa e um tapete grande (composição: o miolo da sala não fica vazio)
        {'art': 'table', 'x': 7, 'y': 5}, {'art': 'chairBack', 'x': 7, 'y': 6},
        {'art': 'rugWideGreen', 'x': 4, 'y': 8, 'solid': 'none'},
        {'art': 'plantPot', 'x': 1, 'y': 5},
        {'art': 'painting1', 'x': 6, 'y': 0, 'solid': 'none'},
        # quarto: prateleira na parede e estante; sala: poltrona perto do abajur
        {'art': 'wallShelf', 'x': 4, 'y': 0, 'solid': 'none'}, {'art': 'bookshelf', 'x': 1, 'y': 6},
        {'art': 'armchair', 'x': 14, 'y': 7},
    ],
    'doors': [{'x': 8, 'y': 10, 'to': 'neighborhood', 'spawn': {'x': 7, 'y': 11}, 'facing': 'down', 'label': 'Sair para o bairro'}],
    'spots': [
        {'id': 'house-alarm', 'label': 'Despertador', 'art': 'alarmRinging', 'usedArt': 'alarmQuiet', 'x': 2, 'y': 1, 'lift': 7,
         'prompt': 'Desliguei o despertador. Bom dia! Vamos começar a manhã?', 'challenge': {'module': 'routine', 'part': 'wake'}},
        {'id': 'house-bed', 'label': 'Cama', 'art': 'bedBlue', 'x': 1, 'y': 1, 'solid': 'all',
         'prompt': 'Esta é a minha cama. Vamos preparar a hora de dormir?', 'challenge': {'module': 'routine', 'part': 'sleep'}},
        {'id': 'house-toys', 'label': 'Brinquedos', 'art': 'toys', 'x': 4, 'y': 6,
         'prompt': 'Meus brinquedos: uma bola e um bloco.'},
        {'id': 'house-window', 'label': 'Janela do quarto', 'cells': [{'x': 3, 'y': 0}],
         'prompt': 'A janela do meu quarto. Dá para ver o bairro lá fora.'},
        {'id': 'house-lamp', 'label': 'Abajur', 'art': 'lampBlue', 'x': 1, 'y': 9,
         'prompt': 'O abajur ilumina o quarto à noite.'},
        {'id': 'house-dog', 'label': 'Cachorro', 'art': 'dog', 'x': 3, 'y': 8, 'animal': 'dog'},
        {'id': 'house-sink', 'label': 'Pia do banheiro', 'art': 'sink', 'x': 7, 'y': 1,
         'prompt': 'Aqui eu lavo as mãos. Vamos aprender o passo a passo?', 'challenge': {'module': 'routine', 'part': 'hygiene'}},
        {'id': 'house-fridge', 'label': 'Geladeira', 'art': 'fridge', 'x': 13, 'y': 1,
         'prompt': 'A geladeira. Quando eu quero alguma coisa, eu mostro para a Gabi.'},
        {'id': 'house-gabi', 'label': 'Gabi', 'name': 'Gabi', 'art': 'personGabi', 'x': 14, 'y': 4,
         'prompt': 'Oi, Noa! Se você precisar de alguma coisa, é só me mostrar.', 'challenge': {'module': 'communication', 'part': 'home'}},
        {'id': 'house-table', 'label': 'Mesa da cozinha', 'art': 'table', 'x': 12, 'y': 3,
         'prompt': 'Hora do lanche! Antes de comer, o que eu faço?', 'challenge': {'module': 'routine', 'part': 'food'}},
        {'id': 'house-sofa', 'label': 'Sofá', 'art': 'sofa', 'x': 12, 'y': 8,
         'prompt': 'Depois da escola eu descanso. Vamos escolher o que fazer?', 'challenge': {'module': 'routine', 'part': 'leisure'}},
        {'id': 'house-backpack', 'label': 'Mochila', 'art': 'backpack', 'x': 10, 'y': 9,
         'prompt': 'Minha mochila da escola. Vamos arrumar?', 'challenge': {'module': 'routine', 'part': 'school'}},
        {'id': 'house-cat', 'label': 'Gato', 'art': 'cat', 'x': 5, 'y': 8, 'animal': 'cat',
         'prompt': 'Este é o meu gato. Vamos conhecer os animais que moram com a gente?', 'challenge': {'module': 'animals', 'part': 'house'}},
    ],
}

# =====================================================================
# Bairro (64 × 44): ilha de grama com ruas de pedra, praça de terra com parquinho, rio à direita.
# Os lugares ficam na mesma posição uns em relação aos outros desde o mapa de 40 × 28:
# casas e escola no alto, praça no meio, fazendinha embaixo à esquerda, zoológico embaixo à
# direita e o rio do lado direito. Planta em design/mundo-aprender.pen (seção 11).
# As ruas principais têm 3 blocos; os caminhos das porteiras e a ponte têm 2 (largura das peças).
# =====================================================================
random.seed(11)
W, H = 64, 44
g = [['~'] * W for _ in range(H)]
def fill(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): g[y][x] = ch
# ilha principal e margem do rio (o rio fica nas colunas 53 e 54), com contorno irregular
fill(1, 1, 52, 42, 'g'); fill(55, 1, 62, 42, 'g')
for y in range(1, 43):
    for x in (1, 52, 55, 62):
        if random.random() < 0.18: g[y][x] = '~'
for x in range(1, 63):
    for y in (1, 42):
        if random.random() < 0.2 and g[y][x] == 'g': g[y][x] = '~'
fill(55, 18, 55, 22, 'g')            # margem inteira onde fica a tartaruga
# ponte sobre o rio (2 colunas × 2 linhas, o tamanho da peça)
fill(53, 14, 54, 15, 'B')
# ruas de pedra (a grama aparece entre as pedras)
fill(3, 13, 52, 15, 's')             # rua principal até a ponte
fill(55, 14, 60, 15, 's')            # chegada do outro lado da ponte
fill(7, 11, 7, 12, 's')              # porta da casa do Noa
fill(14, 11, 14, 12, 's')            # porta da casa da Lia
fill(40, 11, 40, 12, 's')            # porta da escola
fill(27, 16, 29, 40, 's')            # rua para o sul
fill(9, 16, 10, 28, 's')             # caminho da fazendinha
fill(41, 16, 42, 28, 's')            # caminho do zoológico
# praça de terra (cobre a rua sul), parquinho de areia, pátio da escola e trilha do rio
fill(17, 18, 39, 27, 'p')
fill(31, 19, 38, 26, 'a')
fill(45, 6, 50, 11, 'p')
fill(58, 16, 59, 36, 'p')
# fazendinha (cercado de x 2 a 23, y 29 a 41, a mesma linha do zoológico): lago dos patos
FARM = (2, 29, 23, 41)
fill(12, 37, 16, 39, '~')
# zoológico (cercado de x 33 a 51, y 29 a 41): corredor de pedra até o fundo e um recinto por animal
ZOO = (33, 29, 51, 41)
fill(41, 30, 42, 40, 's')            # corredor
fill(34, 30, 39, 34, 'p')            # recinto do leão: terra, pedra e capim seco
fill(44, 30, 50, 34, 'p')            # recinto do elefante: terra, feno e laguinho
fill(48, 33, 50, 34, '~')            # laguinho do elefante
ground = [''.join(r) for r in g]

trees = []
def tree(art, x, y): trees.append({'art': art, 'x': x, 'y': y})
# fileira no topo (atrás das casas) e no alto da outra margem
for x in range(1, 50, 3):
    tree('treeOakFruit' if x % 2 else 'treeOak', x, 0)
for (x, a) in [(56, 'treePine'), (59, 'treeOak')]:
    tree(a, x, 0)
for (x, y, a) in [
    (2, 9, 'treeBig'), (11, 5, 'treeTall'), (19, 7, 'treeTall'),                           # entre as casas
    (22, 5, 'treeApple'), (30, 6, 'treeTall'), (26, 9, 'bush'), (33, 9, 'bush'),           # jardim
    (2, 17, 'treeOak'), (5, 19, 'treePine'), (2, 22, 'treeBig'), (6, 24, 'treeTall'), (3, 25, 'treePine'),  # bosque
    (13, 19, 'treeOak'), (14, 24, 'treeTall'),                                             # lado da praça
    (24, 30, 'treeOak'), (25, 35, 'treeTall'), (31, 31, 'treeTall'),                       # rua sul
    (48, 18, 'treeOakFruit'), (45, 24, 'treeBig'), (50, 25, 'treeTall'),                   # gramado do rio
    (58, 6, 'treeBig'), (61, 10, 'treeTall'), (61, 18, 'treeTall'), (56, 24, 'treeApple'), # outra margem
    (56, 27, 'treePine'), (60, 28, 'treeBig'), (56, 32, 'treeBig'), (60, 33, 'treePine'),  # mata do rio
    (56, 37, 'treePine'), (60, 38, 'treeOakFruit'), (57, 40, 'treeTall'),
]:
    tree(a, x, y)
decor = []
def d(art, x, y, solid='none'): decor.append({'art': art, 'x': x, 'y': y, 'solid': solid})
# flores em canteiros (grupos)
for (x, y, a) in [
    (4, 12, 'flowerPatchYellow'), (9, 12, 'flowerPatchBlue'), (12, 12, 'flowerPatchMix'), (16, 12, 'flowerPatchPink'),   # frente das casas
    (21, 8, 'flowerPatchYellow'), (24, 10, 'flowerPatchMix'), (28, 7, 'flowerPatchBlue'), (29, 11, 'flowerPatchPink'),   # jardim
    (25, 6, 'flowerPatchPink'), (32, 6, 'flowerPatchYellow'), (35, 12, 'flowerPatchMix'), (44, 12, 'flowerPatchYellow'),
    (5, 16, 'flowerPatchPink'), (12, 17, 'flowerPatchYellow'), (15, 17, 'flowerPatchBlue'), (15, 28, 'flowerPatchMix'), (20, 28, 'flowerPatchPink'),  # em volta da praça
    (24, 17, 'flowerPatchMix'), (33, 17, 'flowerPatchYellow'), (40, 20, 'flowerPatchPink'), (44, 17, 'flowerPatchBlue'),
    (46, 21, 'flowerPatchMix'), (49, 23, 'flowerPatchYellow'), (47, 27, 'flowerPatchPink'),                              # gramado do rio
    (25, 38, 'flowerPatchPink'), (26, 41, 'flowerPatchYellow'), (31, 38, 'flowerPatchBlue'), (32, 41, 'flowerPatchMix'), # cantinho da Bia
    (31, 35, 'flowerPatchYellow'), (25, 31, 'flowerPatchBlue'),
    (57, 12, 'flowerPatchPink'), (61, 16, 'flowerPatchBlue'), (56, 22, 'flowerPatchMix'), (61, 25, 'flowerPatchYellow'), # outra margem
    (4, 5, 'sprouts'), (36, 17, 'leaves'), (13, 16, 'leaves'), (30, 28, 'mushroom'), (24, 33, 'mushroomBig'),
    (4, 23, 'mushroomPurple'), (57, 31, 'mushroom'), (61, 36, 'mushroomPurple'), (47, 20, 'leaves'),
]:
    d(a, x, y)
# objetos do bairro (tools/atlas/props.py): bloqueiam só o bloco de baixo
props = [{'art': a, 'x': x, 'y': y} for (a, x, y) in [
    ('mailbox', 6, 11), ('barrel', 4, 9), ('crate', 10, 10), ('barrel', 17, 10), ('pot', 17, 9),   # casas
    ('pot', 39, 11), ('pot', 41, 11),                                                              # porta da escola
    ('lampPost', 20, 10), ('lampPost', 35, 10), ('lampPost', 16, 16), ('lampPost', 40, 17),        # rua e praça
    ('lampPost', 26, 35), ('barrel', 51, 12), ('crate', 44, 10),                                   # rua sul, ponte e pátio
]]
# tufos de grama e pedrinhas espalhados na grama livre (sorteio fixo: o mapa é sempre igual)
taken = {(o['x'], o['y']) for o in decor + trees + props} | {(o['x'], o['y'] + 1) for o in props}
for y in range(2, 42):
    for x in range(2, 62):
        if g[y][x] == 'g' and (x, y) not in taken and random.random() < 0.06:
            d(random.choice(['grassTuft0', 'grassTuft1', 'grassTuft0', 'pebbles']), x, y)
for (x, y, a) in [(22, 36, 'rockBig'), (51, 28, 'rockSmall'), (7, 27, 'rock'), (12, 21, 'stump'), (32, 36, 'stump'), (61, 21, 'rockBig'),
                  (53, 6, 'lily'), (54, 22, 'lilyBig'), (53, 33, 'lily'), (54, 39, 'lilyBig'), (13, 38, 'lily'), (15, 37, 'lilyBig'), (50, 34, 'lily')]:
    d(a, x, y, 'base' if a in ('rockBig', 'stump') else 'none')
d('bridge', 53, 14)   # tools/atlas/props.py: cobre só a água (colunas 53 e 54)
farm_objects = [
    {'art': 'gardenBed', 'x': 14, 'y': 31, 'solid': 'none'}, {'art': 'gardenBed', 'x': 18, 'y': 31, 'solid': 'none'},   # canteiros embaixo das plantas
    {'art': 'chickenHouse', 'x': 4, 'y': 36},
    {'art': 'sunflower', 'x': 13, 'y': 34}, {'art': 'sunflower', 'x': 21, 'y': 34},
    {'art': 'hayBale', 'x': 20, 'y': 39}, {'art': 'hayBale', 'x': 21, 'y': 39}, {'art': 'hayBale', 'x': 7, 'y': 34},
] + [
    {'art': crop, 'x': x0 + i, 'y': 31 + row}
    for x0, rows in [(14, ['cropWheat cropWheat cropCorn', 'cropCorn cropSprout cropSprout', 'cropSprout cropWheat cropCorn']),
                     (18, ['cropCorn cropSprout cropWheat', 'cropWheat cropCorn cropSprout', 'cropSprout cropCorn cropWheat'])]
    for row, line in enumerate(rows) for i, crop in enumerate(line.split())
]
zoo_objects = [
    {'art': 'zooArch', 'x': 40, 'y': 26, 'solid': 'pass'},       # portal sobre o portão (não bloqueia; o Noa passa por trás)
    {'art': 'rockLarge', 'x': 38, 'y': 33},                       # pedra do leão
    {'art': 'acacia', 'x': 34, 'y': 36},                          # árvore da savana, da girafa
    {'art': 'hayBale', 'x': 48, 'y': 30},                         # feno do elefante
    {'art': 'bush', 'x': 47, 'y': 39}, {'art': 'bush', 'x': 50, 'y': 37},   # recinto livre
    {'art': 'plaqueLion', 'x': 40, 'y': 33},                      # plaquinhas viradas para o corredor
    {'art': 'plaqueGiraffe', 'x': 40, 'y': 39},
    {'art': 'plaqueElephant', 'x': 43, 'y': 33},
]
inside = lambda box, o: box[0] <= o['x'] <= box[2] and box[1] <= o['y'] <= box[3]
decor[:] = [o for o in decor if g[o['y']][o['x']] not in 'sa' and not (inside(ZOO, o) and o['art'] != 'lily')]   # nada em cima das pedras, da areia e dos recintos
for (x, y) in [(34, 30), (39, 30), (34, 34), (35, 40), (38, 40), (34, 39), (39, 36)]:
    d('savannaGrass', x, y)

hood = {
    'id': 'neighborhood', 'name': 'Bairro do Noa',
    'welcome': 'Este é o meu bairro. Vamos passear e conhecer as pessoas?',
    'base': 'water',
    'ground': ground,
    'legend': {
        '~': {'solid': True},
        'B': {},
        'g': {'terrains': ['grass']},
        'p': {'terrains': ['grass', 'dirt']},
        'a': {'terrains': ['grass', 'dirt', 'sand']},
        's': {'terrains': ['grass'], 'tile': ['pathStone0', 'pathStone1', 'pathStone2']},
    },
    'buildings': [
        {'x': 5, 'y': 7, 'w': 5, 'h': 4, 'door': 2, 'art': 'houseNoa'},          # casa do Noa: porta em (7, 10)
        {'x': 13, 'y': 7, 'w': 4, 'h': 4, 'door': 1, 'art': 'houseNeighbor'},    # casa da Lia: porta em (14, 10)
        {'x': 37, 'y': 6, 'w': 6, 'h': 5, 'door': 3, 'art': 'school'},           # escola: porta em (40, 10)
    ],
    'fences': [
        {'x': 2, 'y': 29, 'w': 22, 'h': 13, 'gaps': [[9, 29], [10, 29]]},
        {'x': 33, 'y': 29, 'w': 19, 'h': 13, 'gaps': [[41, 29], [42, 29]]},
    ],
    'objects': trees + decor + props + farm_objects + zoo_objects,
    'doors': [
        {'x': 7, 'y': 10, 'to': 'house', 'spawn': {'x': 8, 'y': 9}, 'facing': 'up', 'label': 'Entrar em casa'},
        {'x': 14, 'y': 10, 'to': 'neighbor', 'spawn': {'x': 6, 'y': 7}, 'facing': 'up', 'label': 'Entrar na casa da Lia'},
        {'x': 40, 'y': 10, 'to': 'school', 'spawn': {'x': 8, 'y': 8}, 'facing': 'up', 'label': 'Entrar na escola'},
    ],
    'spots': [
        {'id': 'hood-detective', 'label': 'Amigo Davi', 'art': 'personDavi', 'x': 60, 'y': 22,
         'prompt': 'Oi, eu sou o Davi. Vamos ser detetives e descobrir como as pessoas se sentem?', 'challenge': {'module': 'emotions', 'part': 'situation'}},
        {'id': 'hood-bench', 'label': 'Banco da praça', 'art': 'bench', 'x': 19, 'y': 26,
         'prompt': 'Um banco calmo para sentar. Aqui é um bom lugar para ficar calmo.', 'challenge': {'module': 'emotions', 'part': 'calm'}},
        {'id': 'hood-play', 'label': 'Amigo Caio', 'name': 'Caio', 'art': 'personKid', 'x': 37, 'y': 21,
         'prompt': 'Oi, eu sou o Caio. Estou brincando. Vamos aprender a entrar na brincadeira?', 'challenge': {'module': 'communication', 'part': 'play'}},
        # Parquinho da praça (tools/atlas/playground.py). Brinquedos parados; ao chegar, o Noa brinca uma vez
        # (js/games/world/rides.js): `steps` se repete `times` vezes; com "Reduzir animações", só o quadro
        # `still`. `partner`: quem brinca junto (o desenho dessa pessoa sai do mapa enquanto isso); antes,
        # o Noa pergunta (`ask`) e a pessoa responde (`answer`), na caixa de conversa.
        {'id': 'hood-swing', 'label': 'Balanço', 'art': 'swing', 'x': 32, 'y': 19,
         'prompt': 'Vou balançar! O balanço vai para a frente e para trás.',
         'ride': {'steps': ['swingRide1', 'swingRide2', 'swingRide1', 'swingRide0'], 'times': 3, 'still': 'swingRide1'}},
        {'id': 'hood-seesaw', 'label': 'Gangorra', 'art': 'seesaw', 'x': 33, 'y': 23,
         'prompt': 'O Caio sentou do outro lado. Quando o meu lado sobe, o lado dele desce!',
         'ride': {'steps': ['seesawRide0', 'seesawRide1', 'seesawRide2', 'seesawRide1'], 'times': 3, 'still': 'seesawRide2', 'partner': 'hood-play',
                  'ask': 'Caio, você quer brincar de gangorra comigo?', 'answer': 'Quero! Eu sento do outro lado.'}},
        {'id': 'hood-friend', 'label': 'Amiga Bia', 'art': 'personBia', 'x': 30, 'y': 40,
         'prompt': 'Oi, eu sou a Bia. Vamos contar o que a gente sente?', 'challenge': {'module': 'communication', 'part': 'feelings'}},
        {'id': 'hood-farmer', 'label': 'Fazendeiro Zé', 'art': 'personFarmer', 'x': 12, 'y': 30,
         'prompt': 'Bem-vindo à fazendinha! Vamos conhecer os animais daqui?', 'challenge': {'module': 'animals', 'part': 'farm'}},
        {'id': 'hood-farm-sign', 'label': 'Placa dos animais', 'art': 'sign', 'x': 12, 'y': 28,
         'prompt': 'A placa mostra onde cada animal vive. Vamos ajudar os animais?', 'challenge': {'module': 'animals', 'part': 'homes'}},
        {'id': 'hood-zoo', 'label': 'Tratador Rui', 'name': 'Rui', 'art': 'personKeeper', 'x': 40, 'y': 30,
         'prompt': 'Oi, eu sou o Rui, tratador do zoológico. Vamos ver os animais da savana?', 'challenge': {'module': 'animals', 'part': 'savanna'}},
        # Caminho fechado: a ponte quebrada (quebra-cabeça em js/data/world/closeups/bridge.js).
        # Fica por cima da ponte inteira e bloqueia a passagem até ser consertada.
        # Porteiras trancadas (quebra-cabeças em js/data/world/gates.js): o Zé e o Rui ficam do lado de dentro,
        # porque as atividades deles levam o Noa até os animais cercados.
        {'id': 'hood-farm-gate', 'label': 'Porteira da fazendinha', 'art': 'farmGate', 'x': 9, 'y': 29, 'solid': 'all', 'gate': 'farm',
         'prompt': 'A porteira da fazendinha está trancada com um cadeado.'},
        {'id': 'hood-zoo-gate', 'label': 'Portão do zoológico', 'art': 'zooGate', 'x': 41, 'y': 29, 'solid': 'all', 'gate': 'zoo',
         'prompt': 'O portão do zoológico tem um cadeado diferente: tem sombras de animais.'},
        {'id': 'hood-bridge', 'label': 'Ponte quebrada', 'art': 'bridgeBroken', 'x': 53, 'y': 14, 'solid': 'all', 'gate': 'bridge',
         'prompt': 'A ponte quebrou. Faltam tábuas. Não dá para atravessar o rio.'},
        {'id': 'hood-river', 'label': 'Placa do rio', 'art': 'sign', 'x': 57, 'y': 17,
         'prompt': 'O rio e as árvores. Vamos procurar os animais que vivem aqui?', 'challenge': {'module': 'animals', 'part': 'river'}},
        # Animais: tocar mostra o nome, o som e uma curiosidade (dados do módulo de animais).
        {'id': 'hood-animal-cow', 'label': 'Vaca', 'art': 'cow', 'x': 4, 'y': 31, 'animal': 'cow'},
        {'id': 'hood-animal-horse', 'label': 'Cavalo', 'art': 'horse', 'x': 9, 'y': 34, 'animal': 'horse'},
        {'id': 'hood-animal-chicken', 'label': 'Galinha', 'art': 'chicken', 'x': 8, 'y': 39, 'animal': 'chicken'},
        {'id': 'hood-animal-duck', 'label': 'Pato', 'art': 'duck', 'x': 14, 'y': 40, 'animal': 'duck'},
        {'id': 'hood-animal-lion', 'label': 'Leão', 'art': 'lion', 'x': 36, 'y': 31, 'animal': 'lion'},
        {'id': 'hood-animal-elephant', 'label': 'Elefante', 'art': 'elephant', 'x': 45, 'y': 31, 'animal': 'elephant'},
        {'id': 'hood-animal-giraffe', 'label': 'Girafa', 'art': 'giraffe', 'x': 37, 'y': 36, 'animal': 'giraffe'},
        {'id': 'hood-animal-fish', 'label': 'Peixe', 'art': 'fish', 'x': 54, 'y': 9, 'animal': 'fish'},
        {'id': 'hood-animal-turtle', 'label': 'Tartaruga', 'art': 'turtle', 'x': 56, 'y': 20, 'animal': 'turtle'},
        {'id': 'hood-animal-monkey', 'label': 'Macaco', 'art': 'monkey', 'x': 60, 'y': 7, 'animal': 'monkey'},
        {'id': 'hood-animal-dog', 'label': 'Cachorro', 'art': 'dog', 'x': 10, 'y': 12, 'animal': 'dog'},
    ],
}

# =====================================================================
# Sala de aula (16 × 10)
# =====================================================================
school = {
    'id': 'school', 'name': 'Escola do Noa', 'background': '#5c4452',
    'welcome': 'Esta é a minha sala de aula. A professora está perto do quadro.',
    'ground': room(16, 10, windows=(2, 13), door=8, extra={(6, 0): 'L', (7, 0): 'M', (8, 0): 'M', (9, 0): 'R'}),
    'legend': {**ROOM_LEGEND,
               '.': {'floor': 'floorSchool'},
               'L': {'room': True, 'solid': True, 'tile': 'boardLeft'},
               'M': {'room': True, 'solid': True, 'tile': 'boardMiddle'},
               'R': {'room': True, 'solid': True, 'tile': 'boardRight'}},
    'objects': [
        {'art': 'bookshelf', 'x': 14, 'y': 1}, {'art': 'plantPot', 'x': 13, 'y': 1},
        {'art': 'painting1', 'x': 11, 'y': 0, 'solid': 'none'},
        {'art': 'schoolDesk', 'x': 3, 'y': 4}, {'art': 'chairBack', 'x': 3, 'y': 5},
        {'art': 'schoolDesk', 'x': 5, 'y': 4},
        {'art': 'schoolDesk', 'x': 10, 'y': 4},
        {'art': 'schoolDesk', 'x': 12, 'y': 4}, {'art': 'chairBack', 'x': 12, 'y': 5},
        {'art': 'schoolDesk', 'x': 3, 'y': 7}, {'art': 'chairBack', 'x': 3, 'y': 8},
        {'art': 'schoolDesk', 'x': 12, 'y': 7}, {'art': 'chairBack', 'x': 12, 'y': 8},
        {'art': 'rugWideGreen', 'x': 7, 'y': 3, 'solid': 'none'},
        {'art': 'lampPink', 'x': 1, 'y': 8},
        # cadeira que faltava, mesa da professora e um cantinho de leitura
        {'art': 'chairBack', 'x': 5, 'y': 5},
        {'art': 'teacherDesk', 'x': 10, 'y': 1},
        {'art': 'rugWideBlue', 'x': 12, 'y': 6, 'solid': 'none'}, {'art': 'cabinet', 'x': 14, 'y': 6},
        {'art': 'plantSmall', 'x': 14, 'y': 8},
        {'art': 'posterAbc', 'x': 4, 'y': 0, 'solid': 'none'}, {'art': 'wallClock', 'x': 12, 'y': 0, 'solid': 'none'},
        {'art': 'bookshelf', 'x': 1, 'y': 5},
    ],
    'doors': [{'x': 8, 'y': 9, 'to': 'neighborhood', 'spawn': {'x': 40, 'y': 11}, 'facing': 'down', 'label': 'Sair para o bairro'}],
    'spots': [
        {'id': 'school-teacher', 'label': 'Professora Ana', 'art': 'personTeacher', 'x': 8, 'y': 2,
         'prompt': 'Bom dia! Eu sou a professora Ana. Vamos treinar como falar na sala de aula?', 'challenge': {'module': 'communication', 'part': 'school'}},
        {'id': 'school-board', 'label': 'Quadro', 'cells': [{'x': 6, 'y': 0}, {'x': 7, 'y': 0}, {'x': 8, 'y': 0}, {'x': 9, 'y': 0}],
         'prompt': 'No quadro está escrito: hoje tem aula de desenho.'},
        {'id': 'school-classmate', 'label': 'Colega Téo', 'name': 'Téo', 'art': 'personTeo', 'x': 10, 'y': 5,
         'prompt': 'Oi, Noa! Eu sou o Téo. Às vezes a escola é difícil para mim. Você me ajuda a pensar no que fazer ou dizer?',
         'challenge': {'module': 'emotions', 'part': 'express'}},
        {'id': 'school-drawers', 'label': 'Armário da turma', 'art': 'drawers', 'x': 1, 'y': 1,
         'prompt': 'Aqui ficam os cadernos e os lápis da turma.'},
    ],
}

# =====================================================================
# Casa da Lia, a vizinha (12 × 9): sala à esquerda, cozinha à direita
# =====================================================================
lia_kitchen = {(x, y): 'k' for x in range(7, 11) for y in range(1, 4)}
neighbor = {
    'id': 'neighbor', 'name': 'Casa da Lia', 'background': '#5c4452',
    'welcome': 'Esta é a casa da Lia, a minha vizinha. A Lia está na sala.',
    'ground': room(12, 9, windows=(3, 8), door=6, extra=lia_kitchen),
    'legend': ROOM_LEGEND,
    'objects': [
        {'art': 'painting2', 'x': 1, 'y': 0, 'solid': 'none'},
        {'art': 'wallShelf', 'x': 5, 'y': 0, 'solid': 'none'},
        {'art': 'wallClock', 'x': 10, 'y': 0, 'solid': 'none'},
        {'art': 'plantPot', 'x': 4, 'y': 1},
        {'art': 'kitchenCounter', 'x': 7, 'y': 1}, {'art': 'stove', 'x': 8, 'y': 1},
        {'art': 'kitchenCounter', 'x': 9, 'y': 1}, {'art': 'fridge', 'x': 10, 'y': 1},
        {'art': 'chairLeft', 'x': 7, 'y': 4}, {'art': 'table', 'x': 8, 'y': 4}, {'art': 'chairRight', 'x': 9, 'y': 4},
        {'art': 'rugWidePink', 'x': 2, 'y': 4, 'solid': 'none'},
        {'art': 'armchair', 'x': 1, 'y': 5}, {'art': 'sofa', 'x': 3, 'y': 6}, {'art': 'lampGreen', 'x': 5, 'y': 6},
        {'art': 'tv', 'x': 3, 'y': 3}, {'art': 'drawers', 'x': 10, 'y': 5},
        {'art': 'plantSmall', 'x': 10, 'y': 7},
        {'art': 'rugGreen', 'x': 8, 'y': 6, 'solid': 'none'},
    ],
    'doors': [{'x': 6, 'y': 8, 'to': 'neighborhood', 'spawn': {'x': 14, 'y': 11}, 'facing': 'down', 'label': 'Sair para o bairro'}],
    'spots': [
        {'id': 'hood-neighbor', 'label': 'Vizinha Lia', 'art': 'personLia', 'x': 6, 'y': 4,
         'prompt': 'Oi, eu sou a Lia. Eu tenho fotos dos meus amigos. Você me ajuda a ver o que cada rosto mostra?',
         'challenge': {'module': 'emotions', 'part': 'recognize'}},
        {'id': 'neighbor-aquarium', 'label': 'Aquário', 'art': 'aquarium', 'x': 2, 'y': 1,
         'prompt': 'O aquário da Lia. O peixinho nada devagar.'},
        {'id': 'neighbor-books', 'label': 'Estante', 'art': 'bookshelf', 'x': 1, 'y': 1,
         'prompt': 'A estante da Lia. Ela gosta de livros de bichos.'},
    ],
}

MAPS = [
    (house, 'houseMap', 'Casa do Noa: quarto (esquerda), banheiro (meio), cozinha e sala (direita).'),
    (hood, 'neighborhoodMap', 'O bairro: casa do Noa, escola, praça, fazendinha, zoológico e rio.'),
    (neighbor, 'neighborMap', 'Casa da Lia, a vizinha (entrada pela porta da casa ao lado da casa do Noa).'),
    (school, 'schoolMap', 'Sala de aula da escola do Noa (entrada pela porta da escola, no bairro).'),
]
