# Ferramentas de desenvolvimento

Nada aqui é carregado pelo app. São scripts para servir, desenhar e testar o jogo.
Execute sempre **na pasta do projeto**.

| Ferramenta | Para que serve | Como usar |
| --- | --- | --- |
| `serve.py` | Servidor local sem cache (mudanças aparecem ao recarregar) | `python tools/serve.py` → <http://localhost:8123> |
| `art/` | Arte avulsa em pixel art: `draw_title.py` (tela inicial: `title.png`, `title-logo.png`), `draw_faces.py` (rostos das emoções, `assets/images/emotions/faces/*.png`), `draw_cards.py` (cartões em pixel art 32×32 da rotina e da comunicação, `assets/images/cards/*.png`; peças comuns em `cardkit.py`) e `draw_ui.py` (molduras da interface, `assets/images/world/ui/`) | `python tools/art/draw_ui.py` (rostos: `python tools/art/draw_faces.py [previa.png]`; cartões: `python tools/art/draw_cards.py [previa.png]`) |
| `closeup/` | Cenas de perto (pia, quarto, mochila, quadro, ponte quebrada, cadeado do zoológico). `pixkit.py` tem a paleta e o contorno automático | `python tools/closeup/draw_bedroom.py . <pasta-da-previa>` |
| `atlas/build_atlas.py` | Atlas do mapa (`atlas.png` + `js/data/world/atlas.js`). Peças próprias desenhadas em código ficam em `atlas/own_art.py` e as casas do bairro, cada uma inteira, em `atlas/buildings.py`, e a natureza (árvores grandes, pedras da rua, canteiros, tufos) em `atlas/nature.py` e os objetos do bairro (barril, caixote, vaso, poste, caixa de correio, feno, canteiro da horta) em `atlas/props.py` e os móveis dos interiores em `atlas/furniture.py` e os animais do zoológico (leão, elefante, girafa) em `atlas/zoo_animals.py` e as peças do zoológico (portal, plaquinhas, acácia, capim seco) em `atlas/zoo_props.py`; o quadro de vento de cada árvore (`<nome>Wind`, copa deslocada 1 pixel) sai de `atlas/wind.py` (prévia de cada um: `python tools/atlas/<arquivo>.py previa.png`) | `python tools/atlas/build_atlas.py <pasta-dos-pacotes> tools/atlas/sources/home.png .` |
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
