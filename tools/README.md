# Ferramentas de desenvolvimento

Nada aqui é carregado pelo app. São scripts para servir, desenhar e testar o jogo.
Execute sempre **na pasta do projeto**.
No Windows, se `python` disser "Python não foi encontrado", troque `python` por `py` nos comandos abaixo (ver o README principal).

| Ferramenta | Para que serve | Como usar |
| --- | --- | --- |
| `serve.py` | Servidor local sem cache (mudanças aparecem ao recarregar) | `python tools/serve.py` → <http://localhost:8123> |
| `art/` | Arte avulsa em pixel art: `draw_title.py` (tela inicial: `title.png`, `title-logo.png`), `draw_faces.py` (rostos das emoções, `assets/images/emotions/faces/*.png`), `build_cards48.py` (cartões da rotina e da comunicação, cenas 48×40: roda os geradores abaixo, que gravam em `design/assets/cards-48/` em 1×, 2× e 3× para o `.pen`, e publica em `assets/images/cards/*.png` os nomes da lista `PUBLISHED`), `draw_cards.py` (cartões antigos 32×32, só referência: grava em `design/assets/cards-32/`; cores comuns em `cardkit.py`), `draw_cards48.py` (primeiros cartões-vinheta 48×40; peças em `cardkit48.py` (pessoas), `cast48.py` (cores do Caio e da Gabi), `scenes48.py` (cenários), `props48.py` (mesa, lápis, livro, mochila) e `deck48.py` (registro `@DECK.card` e gravação em 1×, 2× e 3×), close das mãos em `hands48.py`, emoções com pistas no corpo em `poses48.py`; `draw_emotions48.py` faz os cartões de emoção e as folhas de expressões e poses; `draw_gestures48.py` faz os cartões de gesto com as pessoas de perfil de `profile48.py`; `draw_requests48.py` faz os cartões de pedido do módulo de emoções; `draw_investigate48.py` faz as cenas das pistas do Davi (`assets/images/emotions/scenes/*.png`, 3 partes separadas por cena; `py tools/art/draw_investigate48.py prévia.png` mostra as tampas e escreve as áreas em %); `draw_comm48.py`, `draw_hygiene48.py`, `draw_school48.py`, `draw_food48.py` e `draw_play48.py` refazem os blocos comunicação, higiene, escola, comida e brincar e casa com os mesmos nomes de `assets/images/cards/`) e `draw_ui.py` (molduras da interface, `assets/images/world/ui/`: painéis, madeira e os botões `frame-button.png` e `frame-button-primary.png`), `draw_calm.py` (cena do Cantinho da calma, 96×60: `assets/images/world/calm-corner.png`) | `python tools/art/draw_ui.py` (rostos: `python tools/art/draw_faces.py [previa.png]`; cartões: `python tools/art/build_cards48.py`) |
| `closeup/` | Cenas de perto (pia, quarto, mochila, quadro, ponte quebrada, cadeado do zoológico). `pixkit.py` tem a paleta e o contorno automático | `python tools/closeup/draw_bedroom.py . <pasta-da-previa>` |
| `atlas/build_atlas.py` | Atlas do mapa (`atlas.png` + `js/data/world/atlas.js`). Peças próprias desenhadas em código ficam em `atlas/own_art.py` e as casas do bairro, cada uma inteira, em `atlas/buildings.py`, e a natureza (árvores grandes, pedras da rua, canteiros, tufos) em `atlas/nature.py` e os objetos do bairro (barril, caixote, vaso, poste, caixa de correio, feno, canteiro da horta) em `atlas/props.py` e os móveis dos interiores em `atlas/furniture.py` e os animais do zoológico (leão, elefante, girafa) em `atlas/zoo_animals.py` e as peças do zoológico (portal, plaquinhas, acácia, capim seco) em `atlas/zoo_props.py`; o quadro de vento de cada árvore (`<nome>Wind`, copa deslocada 1 pixel) sai de `atlas/wind.py` (prévia de cada um: `python tools/atlas/<arquivo>.py previa.png`) | `python tools/atlas/build_atlas.py <pasta-dos-pacotes> tools/atlas/sources/home.png .` |
| `atlas/add_pieces.py` | Acrescenta ao atlas pronto as peças próprias novas, **sem os pacotes de arte** (prateleiras no fim do `atlas.png`; o que já existe não sai do lugar; uma peça própria que mudou de desenho tem o lugar antigo apagado e vai para o fim). Hoje: parquinho de `atlas/playground.py` (balanço, gangorra, os quadros do Noa brincando neles e o chão de areia, tirado das peças de terra; prévia: `python tools/atlas/playground.py <arquivo.png>`). `atlas/atlas_io.py` grava o índice para os dois scripts | `cd tools/atlas` e `python add_pieces.py ../..` |
| `atlas/compare_atlas.py` | Compara dois atlas peça por peça (faltando, novas, diferentes) | `python tools/atlas/compare_atlas.py <pasta-do-projeto-antes> .` |
| `maps/` | Mapas (`js/data/world/maps/*.js`), desenhados em `maps_design.py` | `python tools/maps/build_maps.py . <pasta-da-previa> tools/maps/maps_design.py` |
| `audio/` | Sons: `make_effects.py` sintetiza os efeitos do jogo (`assets/sounds/effects/*.wav`: escolher, pegar, pôr, achar, estrela, caminho aberto, porta) e `prepare_animals.py` prepara as gravações dos animais (mono, corte de até 2,2 s ou o trecho de `CUTS`, suavização no começo e no fim, volume normalizado); gravações em MP3/OGG passam antes por `decode_to_wav.mjs` (usa o Chrome sem janela para decodificar) | `python tools/audio/make_effects.py`; `node tools/audio/decode_to_wav.mjs <saida> "<arquivo.mp3>=cow" ...`; `python tools/audio/prepare_animals.py <saida>` |
| `test/` | Testes no Chrome sem janela (DevTools Protocol, Node.js): jogam missões, clicam, arrastam e tiram fotos | ver abaixo |

## Atlas e licenças

`build_atlas.py` precisa dos pacotes **Sprout Lands Basic** (pasta `sprout/`) e **Ninja Adventure**
(pasta `ninja/`) numa pasta fora do projeto: a licença do Sprout Lands não permite redistribuir o
pacote. Links em `assets/images/world/CREDITS.md`. `atlas/sources/` tem só peças próprias (`home.png`)
e o Kenney Tiny Town (`town.png`, CC0).

Ao mudar o atlas, confira que só as peças desejadas mudaram (`compare_atlas.py`, com uma cópia do
`atlas.png` e do `atlas.js` de antes): o atlas é montado por nome e o índice é gerado de novo, então
peças novas mudam as posições, mas não os nomes.

## Testes (`test/`)

Precisam do servidor ligado (`python tools/serve.py`) e do Google Chrome. Rode numa pasta de saída
temporária; as fotos e o log ficam em `<saida>/`.

- `cdpquest.mjs <saida> <largura> "<Lugar 1>,<Lugar 2>" [mapa] [progresso-json]`: jogador automático das missões.
  Último argumento opcional `[salvos-json]`: chaves extras do localStorage (ex.: `'{"gates":["farm","zoo"]}'` abre a fazendinha e o zoológico;
  `'{"settings":{"soundEnabled":true}}'` liga os sons). Com `LOG_SOUND=1` antes do comando, o log mostra cada som tocado (`som: star.wav`).
- `cdpclose.mjs <saida> <largura> "<Lugar>" <mapa> <progresso-json> "<ações>"`: cenas de perto
  (`btn:Rótulo`, `tap:x,y`, `drag:x,y>x,y`, `rub:x,y`, `shot:nome`, `stop:x`). Quadro da rotina: `SCENE_W=384`.
- `cdpsink.mjs <saida> <largura>`: a pia inteira (erro de propósito, botão, arrastar, esfregar).
- `cdptitle.mjs <saida> <largura>`: tela inicial (Continuar, Novo jogo, Opções).
- `cdpaudit.mjs <saida> <largura> <posição-json> [preferências-json] [nome] [rota]`: foto de uma tela
  com posição e preferências (alto contraste, tamanho do texto).
- `cdpreach.mjs <saida> <mapa> <x> <y> [salvos-json]`: confere que o Noa chega a todos os lugares do mapa pelo
  "Ir até" (rode depois de mudar um mapa). Caminhos fechados ficam fechados; para abrir:
  `'{"gates":["bridge"]}'` (ponte consertada) ou `'{"settings":{"openPaths":true}}'` (todos).

No Git Bash, use `MSYS_NO_PATHCONV=1` antes do comando quando passar uma rota como `#/`
(senão o Bash troca por um caminho do Windows).
