# assets/sounds/animals — sons dos animais (espaço preparado)

**Situação atual:** nenhum arquivo de som foi incluído (o jogo já toca o arquivo no mapa e nas missões quando ele existir). Não havia gravações com licença verificada,
e o projeto não usa links externos. Enquanto não houver arquivo, o botão **"Ouvir o som"** usa a voz
do aparelho para *imitar* o som (ex.: "Muuu!") e a tela avisa que é uma imitação. A atividade
também pode ser feita sem áudio pelo botão **"Ver o som escrito"**.

## Arquivos esperados

| Arquivo | Animal | Usado em atividade? |
| --- | --- | --- |
| `cow.wav` | Vaca | Sim (Descobrindo os sons) |
| `chicken.wav` | Galinha | Sim (Descobrindo os sons) |
| `cat.wav` | Gato | Sim (Descobrindo os sons) |
| `dog.wav` | Cachorro | Reservado |
| `horse.wav` | Cavalo | Reservado |
| `duck.wav` | Pato | Reservado |
| `lion.wav` | Leão | Reservado (usar rugido suave e baixo) |
| `elephant.wav` | Elefante | Reservado (usar som suave e baixo) |
| `monkey.wav` | Macaco | Reservado |

Girafa, peixe e tartaruga quase não fazem sons audíveis e não precisam de arquivo.

## Especificações (cuidado sensorial)

- Formato `.wav`, mono, 44,1 kHz, 96–128 kbps.
- Duração de **1 a 3 segundos**, com *fade in* e *fade out* curtos (sem início abrupto).
- Volume normalizado (referência: **−16 LUFS**, pico máximo −3 dBFS). O app ainda toca com volume 60%.
- Sem ruído de fundo, ecos, gritos ou sons agudos/estridentes. Rugidos e barridos em versão suave.
- Arquivos leves (até ~100 KB cada).

## Licença (obrigatório)

Use somente gravações próprias ou com licença que permita uso educativo e redistribuição
(ex.: domínio público / CC0, ou CC BY com atribuição). Registre **cada arquivo** em
`CREDITS.md` nesta pasta: nome do arquivo, autor, origem (link), licença e data.

## Como ativar um som

1. Ponha as gravações originais (WAV) numa pasta, cada uma com o nome do animal (`cow.wav`…), e rode
   `python tools/audio/prepare_animals.py <pasta>`: os arquivos prontos aparecem nesta pasta.
2. Ouça cada um. Em `js/data/animals/catalog.js`, no animal correspondente, troque `file: null` por
   `file: 'assets/sounds/animals/<nome>.wav'` (o caminho já está em `expectedFile`).
3. Teste com os sons ligados e desligados.
