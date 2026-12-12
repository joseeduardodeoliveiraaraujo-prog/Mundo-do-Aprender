# AGENTS.md — Regras permanentes do Mundo do Aprender

Este arquivo orienta qualquer pessoa ou agente de IA que trabalhe no projeto. **Leia antes de alterar qualquer arquivo.**

## 1. Público e propósito

- Crianças de **8 a 12 anos com TEA** que **já sabem ler**, com diferentes necessidades de suporte.
- Também podem ser usuários: famílias, terapeutas e professores que acompanham a criança.
- Objetivo: aprendizagem com segurança, previsibilidade e autonomia. Nunca pressão ou competição.

## 2. Fluxo de trabalho

- O projeto é construído **em etapas**. Não avance para a próxima etapa nem implemente funcionalidades de outra etapa sem autorização explícita do responsável.
- Antes de criar algo, verifique se já existe um componente, utilitário ou estilo que resolva.
- Ao terminar uma etapa: liste os arquivos criados/alterados, confira os caminhos, explique como testar e informe pendências.

## 3. Tecnologias (obrigatórias)

- HTML5, CSS3, JavaScript puro com **ES Modules** (`import`/`export`, caminhos relativos **com** extensão `.js`).
- `localStorage` como único armazenamento.
- **Proibido:** React, Vue, Angular, Svelte, jQuery ou qualquer framework de interface; backend, banco de dados, autenticação; bundlers, transpiladores ou etapa de build; dependências via npm/CDN sem aprovação.
- **Dependência aprovada:** **Phaser 4** (jogos 2D), arquivo local em `js/vendor/phaser.esm.min.js` (sem npm, sem CDN). Use-o só por meio de `createGameStage` (`js/components/gameStage.js`), que o carrega sob demanda. O Phaser desenha **apenas a cena**: textos, instruções, botões e falas ficam em HTML, fora do canvas. Toda ação feita na cena precisa de alternativa por teclado e por botões HTML.
- Deve funcionar em navegadores atuais (Chrome, Edge, Firefox, Safari) servido por servidor estático simples.

## 4. Arquitetura e responsabilidades

| Arquivo/pasta | Responsabilidade |
| --- | --- |
| `js/main.js` | Só inicializa e conecta as peças. Sem lógica de negócio. |
| `js/navigation.js` | Roteamento por hash. Não conhece telas específicas. |
| `js/settings.js` | Estado das preferências e aplicação no `<html>`. |
| `js/storage.js` | **Único** ponto de acesso ao `localStorage`. |
| `js/progress.js` | Progresso das atividades (`markActivityCompleted`, `getModuleProgress`, `getCompletedActivityIds`, `getLastActivityId`, `saveLastActivity`). |
| `js/audio.js` | Sons curtos (`playSound({ file })`, `stopSound`). Volume 60%, um som por vez; sem arquivo, nada toca (a forma escrita fica na tela). |
| `js/soundEffects.js` | Efeitos do jogo e sons gravados dos animais (Web Audio): `playEffect(nome)` (select, pick, place, found, star, unlock, door; arquivos de `tools/audio/make_effects.py`) e `playClip(arquivo)` (um por vez, toca junto com a fala escrita). Só com "Sons ligados"; os efeitos também respeitam "Efeitos do jogo". Nunca som de erro. |
| `js/undoHistory.js` | `createHistory(inicial)` para Desfazer/Recomeçar. |
| `js/modules.js` | Catálogo dos módulos (fonte única de id, rota, título, ícone, carregamento). |
| `js/components/` | Peças de interface reutilizáveis, sem conteúdo de atividade (ver seção 5.1). |
| `js/vendor/` | Bibliotecas de terceiros aprovadas, sem alteração. Origem, versão e licença em `js/vendor/CREDITS.md`. |
| `js/views/` | Telas que não são jogos: `titleScreen.js` (tela inicial, rota `/`: Continuar, Novo jogo, Opções, Como jogar) e avisos. |
| `js/games/<modulo>.js` | Ponto de entrada de cada jogo: exporta `render(view, module)`. |
| `js/games/world.js` | **Tela principal do app**: o jogo "Bairro do Noa" (rota `/jogo`). Liga a cena, as falas de Noa, os botões e os desafios. |
| `js/games/world/` | Motor do jogo (Phaser, pixel art visto de cima): `worldScene.js` (cena, portas, o que está perto), `worldCamera.js` (atlas, câmera que segue o Noa e sobe quando a caixa de conversa cobre a parte de baixo do mapa, transição entre mapas, cursor), `dialogInset.js` (mede quanto a caixa de conversa cobre do mapa e avisa a câmera), `mapView.js` (desenho: encaixe automático, profundidade, sombras, marcadores), `selection.js` (destaque do lugar perto do Noa: contorno no desenho e um pulinho único), `ambient.js` (movimento de ambiente: vento nas copas, pessoas olhando em volta e gestos dos animais), `rides.js` (balanço e gangorra: ao chegar, o Noa brinca uma vez — quadros `<brinquedo>Ride<n>` do atlas, descritos em `ride` no lugar do mapa; com "Reduzir animações", um quadro parado; mexer o Noa termina a brincadeira), `starCounter.js` (contador de estrelas, que fica dourado uma vez ao ganhar) e `celebration.js` (a estrela que sobe do lugar no mapa), `autotile.js` (peças de grama/terra/paredes/cercas pelos vizinhos), `mapModel.js` (o que bloqueia), `freeWalker.js` (Noa andando livremente, animado), `grid.js` (blocos e pontos, caminho mais curto), `keyboard.js`, `placesList.js` (botões "Ir até um lugar"), `nextStep.js` (botão "Próximo passo": diz o que fazer agora e leva o Noa até lá, na ordem de `journey` em `js/data/world/world.js`), `dayAgenda.js` ("Agenda do dia": o dia do Noa em partes, com o desenho de cada lugar, o que já foi feito e o que vem agora; mesma `journey`), `stickerAlbum.js`, `albumSticker.js` e `albumState.js` ("Álbum de figurinhas": livro aberto com uma aba por página e as figurinhas numeradas, em grupos por lugar, de `album` em `js/data/world/world.js`; figurinha ganha com um desafio feito no lugar ou ao encontrar o animal no mapa, salvo em `STORAGE_KEYS.ALBUM`; "Novo jogo" apaga), `atlasArt.js` (desenho de um lugar do atlas fora do canvas, nítido), `worldMenu.js` e `gamePanel.js` (menu do jogo ao lado do mapa: botões grandes Agenda, Álbum e Ir até, com desenho e contador, cada um abrindo uma janela `<dialog>`), `calmCorner.js` ("Cantinho da calma": pausa aberta a qualquer momento, até no desafio; para o jogo e mostra ideias em passos que só avançam com toque; dados em `js/data/world/calmCorner.js`), `worldState.js` (posição salva, com a versão dos mapas: ao redesenhar um mapa, aumente `version` em `js/data/world/world.js` e o Noa volta ao começo, sem perder estrelas), `challengePanel.js` (abre uma atividade como desafio), `gates.js` (caminhos fechados por quebra-cabeça: o que já foi aberto, salvo) e `gateQuest.js` (monta a missão do quebra-cabeça). `quest/`: missões no próprio mapa (`questRunner.js`, `dialogBox.js`, `questHud.js` — painel de objetivo, na coluna ao lado do mapa (no celular, embaixo dele), sozinho durante a missão, para não cobrir o jogo: objetivo e contador, um cartão por item que é o próprio botão, com o estado escrito ("Pegar", "Na mão", "Já levei"), e a faixa "Agora" com uma instrução só; nunca repita o mesmo item em lista e em botão; nas pistas do Davi, a foto da história com uma tampa por pista que falta — `sceneCrop.js`, que recorta e amplia a pista "de perto" em pixels inteiros, e `adapters/`, um tradutor atividade → missão por módulo). `closeup/`: cenas de perto, em que a criança faz cada passo com as mãos (`closeupScene.js` desenha e anima; `closeupCard.js` monta cartões com pictograma; `closeup.js` confere as tarefas — em ordem, em qualquer ordem com `needs`, objetos que não servem e regras de sequência — e mostra o painel; `closeupChoice.js` faz os botões "escolher e pôr", que não entregam a resposta: primeiro a peça, depois o lugar). |
| `js/data/world/` | Dados do jogo: `world.js` (mapas, início, textos, formato dos mapas e `questBindings`: passo da atividade → lugar do mapa; nas pistas do Davi, onde fica cada lupa e o nome do lugar), `closeups/` (cenas de perto: `sink.js`, `bridge.js`, `zooLock.js`, `bedroom.js`, `backpack.js`, `board.js`; `index.js` liga atividade → cena; formato descrito em `sink.js`), `gates.js` (caminho fechado → quebra-cabeça), `calmCorner.js` (ideias do Cantinho da calma), `atlas.js` (índice e tamanho das imagens de `assets/images/world/atlas.png`; gerado por `tools/atlas/build_atlas.py` ou, só para peças próprias novas, por `tools/atlas/add_pieces.py`; não editar à mão) e `maps/<lugar>.js` (um arquivo por mapa, gerado por `tools/maps/build_maps.py` a partir de `tools/maps/maps_design.py`). |
| `js/data/<modulo>.js` | **Somente dados** das atividades. Sem lógica, sem acesso ao DOM. |
| `js/data/cards.js` | `cardImage(nome)`: caminho dos cartões em pixel art da rotina e da comunicação, em `assets/images/cards/`: cenas de 48×40 geradas por `tools/art/build_cards48.py` (referência visual em `design/mundo-aprender.pen`). Mostre-os em tamanhos inteiros, na proporção 6:5 (96×80, padrão do CSS; 144×120; 48×40); o CSS já os amplia sem borrar. |
| `css/global.css` | Tokens, reset e layout do app (cabeçalho, área principal). |
| `css/components.css` | Estilos dos componentes de `js/components/`. |
| `css/world.css` | Jogo "Bairro do Noa": tela, mapa, moldura e painel de desafio. |
| `css/world-agenda.css` | "Agenda do dia" do Bairro do Noa. |
| `css/world-album.css` | "Álbum de figurinhas" do Bairro do Noa. |
| `css/world-calm.css` | "Cantinho da calma" do Bairro do Noa. |
| `css/world-menu.css` | Menu do jogo do Bairro do Noa: botões grandes e janelas. |
| `css/quest.css` | Missões no mapa: caixa de diálogo, painel de objetivo, cartões de resposta e mesa. |
| `css/quest-overlay.css` | Conversa das missões por cima do mapa: caixa de fala baixa, presa embaixo do mapa (o painel de objetivo fica na coluna ao lado, ver `world.css`). Decide pela largura do mapa (`@container world-screen`), não da janela; mapa estreito deixa a caixa embaixo dele. Carregado depois de `quest.css`. |
| `css/closeup.css` | Cenas de perto (pia, quarto, mochila, quadro da rotina). |
| `css/title.css` | Tela inicial do jogo. |
| `css/pixel-ui.css` | Botões e janelas em pixel art do jogo e da tela inicial: todo `.button` dentro de `.world` e `.title-screen` usa as molduras de `assets/images/world/ui/` (`frame-button.png`, `frame-button-primary.png`, `frame-panel.png`). Carregado logo depois de `components.css`. |
| `tools/` | Ferramentas de desenvolvimento, fora do app (ver `tools/README.md`): servidor sem cache, geradores de arte (atlas, mapas, cenas de perto, molduras, tela inicial) e testes no Chrome sem janela. |
| `.claude/skills/` | Skills do Claude Code para este projeto (ex.: `pixel-art-art-director`, direção de arte da pixel art). Não são carregadas pelo app. |
| `css/games.css` | Estrutura comum dos jogos e estilos específicos com prefixo do módulo. |
| `css/accessibility.css` | Preferências do usuário e recursos de acessibilidade. **Sempre o último CSS.** |

### Contrato dos jogos

```js
// js/games/<modulo>.js
export function render(view, module) {
  // desenha dentro de `view` (nunca em document.body)
  // pode retornar uma função de limpeza (timers, listeners, sons)
  return () => { /* limpeza */ };
}
```

- Se um jogo crescer, divida em subpasta `js/games/<modulo>/` mantendo `js/games/<modulo>.js` como ponto de entrada.
- Conteúdo (textos, imagens, respostas) vem de `js/data/`, nunca escrito direto na lógica do jogo.

### O jogo e os módulos

O app abre na tela inicial do jogo "Bairro do Noa" (`#/`); o jogo fica em `#/jogo`. Os módulos continuam existindo como **conteúdo**: cada `js/games/<modulo>.js` exporta `renderChallengeActivity(activity, navigation, complete)`, e um lugar do mapa com `challenge: { module, part }` abre as atividades daquela parte. As rotas antigas (`#/rotina` etc.) levam à tela inicial.

Para colocar um desafio novo no mundo: crie a atividade nos dados do módulo e, se for uma parte nova, adicione um lugar (`spots`) num mapa de `js/data/world/maps/`.

Cada atividade vira uma **missão no mapa** por um tradutor em `js/games/world/quest/adapters/<modulo>.js` (conversa, procurar, pegar e levar). Uma atividade de passos pode virar uma **cena de perto**: desenhe as peças (PNG em `assets/images/world/closeup/<cena>/`), descreva a cena em `js/data/world/closeups/<cena>.js` (peças, ações por passo e animações) e ligue a atividade em `closeups/index.js`. Toda ação da cena precisa de um botão equivalente (`actions`).

**Caminhos fechados por quebra-cabeça:** um lugar com `gate: '<id>'` bloqueia a passagem (ex.: a ponte quebrada do rio) até a criança resolver o quebra-cabeça descrito em `js/data/world/gates.js`: uma cena de perto (ponte: `closeups/bridge.js`; cadeado do zoológico: `closeups/zooLock.js`) ou achar e levar um objeto no mapa (chave da fazendinha). Se a atividade de alguém leva o Noa até lugares atrás do caminho fechado, essa pessoa fica do lado de dentro. Não dá estrela; resolvido, fica aberto (salvo em `STORAGE_KEYS.GATES`; "Novo jogo" fecha de novo). A preferência **Caminhos sempre abertos** (Configurações → Ajuda no jogo) abre todos, para quem precisa de menos etapas. Nunca tranque o essencial (casa do Noa, escola).

### Adicionar um novo módulo

1. Criar `js/data/<id>.js` e `js/games/<id>.js`.
2. Adicionar a entrada em `js/modules.js` (incluindo `illustration` e `data`).
3. Adicionar `--color-<id>-soft`, `-accent`, `-strong` e o seletor `[data-module="<id>"]` em `css/global.css` (e a versão em alto contraste em `css/accessibility.css`).
4. Adicionar o ícone em `assets/icons/<id>.svg` e a ilustração em `assets/images/modules/<id>.svg`.

## 5. Convenções de código

- **Identificadores em inglês** (variáveis, funções, arquivos, ids de módulo). **Textos para o usuário em português do Brasil.** Comentários em português.
- `camelCase` para variáveis/funções, `UPPER_SNAKE_CASE` para constantes, nomes de arquivo em `camelCase.js`.
- Classes CSS no padrão BEM: `.bloco`, `.bloco__elemento`, `.bloco--variacao`.
- Use os tokens CSS (`var(--space-3)`, `var(--color-text)`); não repita valores de cor/espaço soltos.
- Use unidades `rem` para textos e espaçamentos (respeitam o tamanho de texto escolhido).
- Crie elementos com `el()` de `js/components/dom.js`. **Nunca use `innerHTML` com dados variáveis.**
- Arquivos pequenos e focados (referência: até ~200 linhas). Acima disso, divida.
- Sem código duplicado: extraia para `components/` ou um utilitário.
- Sem `console.log` esquecido; use `console.warn`/`console.error` só para problemas reais.

### 5.1 Componentes disponíveis (use-os; não recrie)

| Precisa de… | Use |
| --- | --- |
| Criar elementos | `el()` — `components/dom.js` |
| Ícone de interface | `createIcon(nome)` ou `<span data-icon="nome">` — `components/icons.js` |
| Botão de ação / link com cara de botão | `createButton` / `createLinkButton` — `components/button.js` (variantes: primary, secondary, ghost, module) |
| Preencher textos com valores (`'{name}'`) | `fillTemplate` — `components/text.js` |
| Feedback | `createFeedback({ tone: 'success' | 'encourage' | 'info' })` — `components/feedback.js` (use `announce: false` dentro de uma região `role="status"`) |
| Tela de atividade | `createActivityFrame` — `components/activityFrame.js` (título, instrução, "Repetir instrução", alternativas e feedback; a saída fica no painel de desafio) |
| Alternativas de resposta | `createChoiceButton`, `createChoiceGroup`, `setSelectedChoice` — `components/choiceButton.js` (seleção múltipla: controle `aria-pressed` direto) |
| Ordenar cartões | `createSortableList` — `components/sortableList.js` (Pointer Events + botões ↑/↓) |
| Quebra-cabeça "peça → lugar" | `createPlacementBoard` — `components/placementBoard.js` (arrastar e soltar com cópia que segue o dedo/mouse, destaque do lugar, rolagem automática na borda, encaixe e retorno animados; toque→toque opcional com `tapToPlace`; teclado sempre). `accepts` decide o que cada lugar aceita (o resto volta, com `onReject`). O módulo posiciona os lugares (`slots`) e reage em `onPlace`. |
| Desfazer / Recomeçar / Conferir | `createActivityControls` — `components/activityControls.js` |
| Mostrar resultado e registrar progresso | `showResult(frame, resultado, complete)` — `components/activityFrame.js` |
| Som opcional | `createSoundPlayer({ sound })` — `components/soundPlayer.js` ("Ouvir o som"/"Ouvir de novo" + "Ver o som escrito") |
| Abrir as atividades de uma parte de um módulo | Lugar no mapa com `challenge: { module, part }` — `games/world/challengePanel.js` (o módulo só exporta `renderChallengeActivity`) |
| Ligar/desligar sons dentro da atividade | `createSoundToggle` — `components/soundToggle.js` (chame `destroy()` na limpeza) |
| Personagem com balão de fala | `createCompanion` — `components/companion.js` (recebe `character: { name, poses }`; `say` responde a uma ação e pode tocar um som gravado, `show` não toca nada) |
| Cena em camadas que muda com a ação | `createSceneLayers` — `components/sceneLayers.js` |
| Cena de jogo 2D (Phaser) | `createGameStage({ width, height, label, texts, createScene })` — `components/gameStage.js` (carrega o Phaser sob demanda, ajusta à largura, `scene.registry.get('reduceMotion')`, sem som e sem teclado do Phaser; destrói o jogo sozinho quando sai da tela) |
| Diálogo | `<dialog>` no index.html + botão com `data-dialog-open="id"` — `components/dialog.js` |

### 5.2 Identidade visual

- Cores só por tokens. Cada módulo tem `--color-<id>-soft` (fundos), `-accent` (detalhes) e `-strong` (botões/preenchimentos, texto branco ≥ 4.5:1). Dentro de `[data-module]`, use `--module-soft / --module-accent / --module-strong`.
- Cartões e painéis: cantos `--radius-xl`, borda fina, sombra `--shadow-sm`. Botões: formato pílula. **No jogo e na tela inicial** (`.world`, `.title-screen`) vale a pixel art: cantos retos e molduras de `css/pixel-ui.css` (fundo `--color-pixel-panel`); não misture cantos arredondados ali. O cabeçalho do app e as janelas de Ajuda/Configurações seguem o estilo arredondado.
- Sem gradientes, sem sombras pesadas, sem animações decorativas.
- Ilustrações em `assets/images/modules/` (SVG, estilo chapado, poucas cores da paleta, sem contorno grosso).
- **Pixel art do jogo:** siga `assets/images/world/PALETTE.md` (tamanho do pixel por cena, contorno `#6b4b5b`, luz de cima/esquerda, 3 tons por material, sombras translúcidas). Desenhe pelos geradores de `tools/` (ver `tools/README.md`).
- **Media queries:** `1rem` = 16px (padrão do navegador), não 18px. Pontos de quebra atuais: 36rem (576px), 40rem (640px), 48rem (768px), 64rem (1024px, tela inicial), 72rem (1152px), 80rem e 96rem (1280px e 1536px, só a imagem da tela inicial).
- **Cartão clicável:** a área de toque usa `.card__action::after`. Nunca aplique `transform`, `translate`, `filter` ou `position` em `.card__action` ou nos estados dele (`:hover`, `:active`) — isso encolhe a área clicável. Para "pressionado", use `box-shadow`; para hover, mude a cor.
- Telas devem funcionar de 320px a 1920px sem rolagem horizontal, inclusive com texto "Muito grande".
- **Arrastar e soltar:** use Pointer Events (o drag-and-drop nativo do HTML não funciona com toque). Sempre ofereça uma alternativa por botões. Ouça `pointermove/pointerup` na janela (mover o elemento no DOM solta a captura do ponteiro) e desligue `overflow-anchor` durante o arrasto (senão a página "pula" em telas roladas). No toque, arraste por uma alça com `touch-action: none`, para o resto do cartão continuar rolando a página.
- Estilos específicos de um módulo podem ir para `css/<modulo>.css` (ex.: `css/animals.css`; módulos grandes podem dividir: `css/emotions-detective.css`, `css/emotions-missions.css`), carregado antes do `accessibility.css`.

## 6. Diretrizes de design para TEA (obrigatórias)

**Previsibilidade**
- Layout consistente: cabeçalho do app, fala do Noa, mapa e botões sempre no mesmo lugar; no desafio, "Voltar a explorar" sempre no topo.
- Antes de cada atividade, mostrar o que vai acontecer e quantos passos tem.
- Nada muda na tela sem ação da criança (sem trocas automáticas, carrosséis ou pop-ups inesperados).

**Carga sensorial**
- Paleta suave e pouco saturada; fundos lisos; sem padrões visuais intensos.
- **Proibido:** piscar, tremer, flashes, animações em loop ou muito rápidas.
- **Exceção — movimento de ambiente do mapa** (vento nas copas, gestos ocasionais de pessoas e animais): permitido só se for lento, pequeno (1 pixel ou troca de quadro), com ritmo diferente em cada peça (nada sincronizado), sem piscar e sem mudar nada de lugar. Sempre desligado com "Reduzir animações" e parado quando o jogo pausa. Fica em `js/games/world/ambient.js`.
- Animações curtas e discretas, sempre desativadas quando `data-motion="reduced"`.
- **Nenhum som automático.** Todo som depende de `soundEnabled` (desligado por padrão) e de ação da criança. Volume moderado, sons suaves.

**Compreensão**
- Uma instrução por vez, com frases curtas, concretas e literais (evitar metáforas, ironia e expressões figuradas).
- Texto sempre acompanhado de imagem ou ícone (apoio visual).
- **Sem voz sintética:** o jogo não lê os textos em voz alta (o público já lê). Só tocam os efeitos do jogo e as gravações (ex.: sons dos animais).
- Poucas opções por tela (referência: 2 a 4), com espaço entre elas.

**Feedback e motivação**
- Feedback positivo e calmo. **Nunca** punir, mostrar "X" vermelho grande, sons de erro ou mensagens negativas.
- No erro: incentivo gentil e nova tentativa ("Vamos tentar de novo?").
- **Sem limite de tempo, cronômetros, rankings ou competição.**
- Permitir pausar, sair e voltar a qualquer momento sem perder o que foi feito.

**Diferentes níveis de suporte**
- Atividades devem prever variações de dificuldade/apoio (mais pistas visuais, menos opções, passos menores), definidas nos dados.

## 7. Acessibilidade (WCAG 2.1 AA como mínimo)

- HTML semântico (`button` para ações, `a` para navegação, títulos em ordem, `lang="pt-BR"`).
- Tudo utilizável por teclado; foco sempre visível (não remover `outline` sem substituto).
- Cada tela tem exatamente um `<h1>` (o roteador move o foco para ele).
- Áreas de toque de no mínimo `var(--touch-target)` (≥ 48px).
- Contraste de texto ≥ 4.5:1; testar também em alto contraste e nos três tamanhos de texto.
- Imagens com significado têm `alt` descritivo; imagens decorativas usam `alt=""`.
- Informação nunca transmitida só por cor.

## 8. Dados das atividades

Cada arquivo de `js/data/` exporta um objeto congelado:

```js
export const emotionsData = Object.freeze({
  moduleId: 'emotions',
  version: 1,
  activities: [ /* ... */ ],
});
```

Campos base sugeridos para cada atividade (ajustar e documentar na etapa de cada módulo):

| Campo | Tipo | Descrição |
| --- | --- | --- |
| `id` | `string` | Único e estável (usado para salvar progresso). Ex.: `emotions-happy-01`. |
| `title` | `string` | Título curto. |
| `instruction` | `string` | Uma instrução curta e literal. |
| `supportLevel` | `1 \| 2 \| 3` | Nível de apoio para o qual a atividade foi pensada. |
| `image` | `{ src, alt }` | Caminho relativo ao `index.html` e texto alternativo. |
| `audio` | `string?` | Som gravado opcional em `assets/sounds/`. |

- Nunca mudar o `id` de uma atividade já publicada (o progresso salvo depende dele).
- Ao mudar a estrutura dos dados, incrementar `version`.
- Além de `activities`, o arquivo de dados pode exportar catálogos e textos do módulo (ex.: `emotions`, `parts`, `messages` em `js/data/emotions.js`). Textos exibidos ficam nos dados, não na lógica.
- Respostas: preferir vários níveis de adequação (ex.: `likely`/`possible`/`unlikely`) a certo/errado quando o tema admitir mais de uma resposta.

## 9. Armazenamento

- Use apenas `readValue`, `writeValue`, `removeValue`, `clearAppData` de `js/storage.js`.
- Registre novas chaves em `STORAGE_KEYS`. Todas recebem o prefixo `mundo-do-aprender:`.
- Sempre trate dados ausentes ou corrompidos com valores padrão (ver `sanitize` em `settings.js`).
- Progresso exibido deve vir de `getModuleProgress`; nunca mostrar números fictícios.
- Não salvar dados pessoais identificáveis da criança (nome completo, foto, diagnóstico).

## 10. Assets

- Sons: só arquivos locais com licença registrada em `CREDITS.md` da pasta; siga as especificações de `assets/sounds/animals/README.md` (1–3 s, volume normalizado, sem início abrupto). Efeitos do jogo: gerados por `tools/audio/make_effects.py` (`assets/sounds/effects/`). Todo som precisa de uma alternativa escrita.
- Ícones em `assets/icons/` (SVG). Imagens e sons em `assets/images/<modulo>/` e `assets/sounds/<modulo>/`.
- Nomes de arquivo em minúsculas, sem acentos, com hífen.
- Arquivos leves; registrar origem e licença de material de terceiros em `CREDITS.md` na pasta correspondente.

## 11. Checklist antes de concluir qualquer tarefa

- [ ] A aplicação abre sem erros no console.
- [ ] Todos os `import` e caminhos de assets existem.
- [ ] Funciona só com teclado; foco visível.
- [ ] Testado com alto contraste, texto "Muito grande" e "Reduzir animações".
- [ ] Testado em celular (~375px), tablet retrato (768px), tablet paisagem (1024px) e computador.
- [ ] Em grades de telas de módulo, colunas com `minmax(0, 1fr)` (conteúdo largo não pode alargar a tela).
- [ ] Nenhum som toca sem ação da criança e com sons desligados.
- [ ] Nada de framework, backend ou dependência nova.
- [ ] README.md e este arquivo atualizados, se a estrutura mudou.
