/**
 * O jogo "Bairro do Noa" (somente dados): mapas, ponto de partida e textos.
 *
 * Formato de um mapa (js/data/world/maps/):
 *   id, name, welcome   identificador, título da tela e fala de Noa ao chegar
 *   base?               imagem embaixo de tudo (ex.: 'water' no bairro)
 *   background?         cor atrás do mapa (fora das paredes dos cômodos)
 *   ground: string[]    uma letra por bloco de 16×16, lida pela `legend`:
 *     { terrains?: ['grass', 'dirt'] (encaixe automático), room?: true (parede de cômodo),
 *       floor?: imagem de piso, tile?: imagem por cima (ou lista de variações, escolhida pela posição), solid?: true }
 *   objects             [{ art, x, y, solid?: 'base'|'all'|'none'|'pass', lift? }] (x, y = canto superior esquerdo;
 *                       'base' bloqueia só a linha de baixo, então Noa passa atrás das copas;
 *                       'pass' não bloqueia, mas quem anda atrás fica escondido, ex.: o portal do zoológico)
 *   buildings           [{ x, y, w, h, door, art? }] casa vista de fora (bloqueia a área, menos a porta);
 *                       `art`: casa desenhada inteira no atlas; sem ela, telhado + parede com porta
 *   fences              [{ x, y, w, h, gaps: [[x, y]] }] cerca retangular com porteiras
 *   doors               [{ x, y, to, spawn: {x,y}, facing, label }] passagem para outro mapa
 *   spots               lugares que Noa usa:
 *     { id, label, name? (nome de quem fala na conversa), art + x + y (ou cells: [{x,y}]), prompt, solid?, lift?,
 *       challenge?: { module, part }   abre uma atividade daquela parte do módulo
 *       usedArt?                       troca a imagem no primeiro uso
 *       removeOnUse?, donePrompt?      objeto que some ao ser usado
 *       animal?                        id em js/data/animals/catalog.js: Noa diz nome, som e curiosidade
 *       gate?                          caminho fechado: bloqueia até a criança resolver o quebra-cabeça
 *                                      (js/data/world/gates.js); depois some e fica aberto (salvo) }
 * Coordenadas em blocos: x = coluna, y = linha, começando em 0.
 * Nomes das imagens: js/data/world/atlas.js.
 */

import { houseMap } from './maps/house.js';
import { neighborhoodMap } from './maps/neighborhood.js';
import { neighborMap } from './maps/neighbor.js';
import { schoolMap } from './maps/school.js';

export const worldData = Object.freeze({
  version: 3, // muda quando um mapa é redesenhado: o lugar salvo do Noa volta ao começo (worldState.js)
  maps: Object.freeze({ house: houseMap, neighborhood: neighborhoodMap, neighbor: neighborMap, school: schoolMap }),
  start: Object.freeze({ map: 'house', x: 3, y: 5, facing: 'down' }),
  /**
   * Quantos blocos a câmera mostra, pela largura da janela (sempre 3:2). Em telas
   * largas a câmera fica mais longe (mostra mais do mapa); no celular, mais perto,
   * para pessoas e objetos continuarem fáceis de tocar. Vale a maior `minWidth`
   * que couber; é escolhido ao abrir o jogo.
   */
  views: Object.freeze([
    Object.freeze({ minWidth: 0, cols: 12, rows: 8 }),
    Object.freeze({ minWidth: 640, cols: 15, rows: 10 }),
    Object.freeze({ minWidth: 1024, cols: 18, rows: 12 }),
  ]),
  /**
   * Um dia do Noa, da manhã em casa até a hora de dormir, em partes. Usado pelo botão
   * "Próximo passo" (js/games/world/nextStep.js), que segue esta ordem, e pela "Agenda do dia"
   * (js/games/world/dayAgenda.js), que mostra o que já foi feito e o que vem agora.
   * `steps`: ids de lugares com desafio ou caminho fechado; o caminho fechado vem antes de
   * quem está atrás dele.
   */
  journey: Object.freeze([
    Object.freeze({ title: 'Manhã em casa', steps: Object.freeze(['house-alarm', 'house-sink', 'house-table', 'house-backpack', 'house-gabi', 'house-cat']) }),
    Object.freeze({ title: 'Na escola', steps: Object.freeze(['school-teacher', 'school-classmate']) }),
    Object.freeze({ title: 'Tarde no bairro', steps: Object.freeze(['hood-play', 'hood-friend', 'hood-detective', 'hood-bench', 'hood-neighbor']) }),
    Object.freeze({ title: 'Passeios', steps: Object.freeze(['hood-farm-gate', 'hood-farmer', 'hood-farm-sign', 'hood-zoo-gate', 'hood-zoo', 'hood-bridge', 'hood-river']) }),
    Object.freeze({ title: 'Noite em casa', steps: Object.freeze(['house-sofa', 'house-bed']) }),
  ]),
  /**
   * "Álbum de figurinhas" (js/games/world/stickerAlbum.js): um livro aberto com uma aba por
   * página. Cada página tem grupos por lugar (`place` dá a cor: home, school, hood, farm, zoo,
   * river); a primeira metade dos grupos fica na folha da esquerda, o resto na da direita.
   * `stickers` são ids de lugares do mapa; o número da figurinha segue a ordem do álbum.
   * A figurinha é ganha com um desafio feito no lugar ou, se for um animal, ao encontrá-lo
   * no mapa (js/games/world/albumState.js). A imagem é a do próprio lugar (`art`).
   */
  album: Object.freeze([
    Object.freeze({ title: 'Amigos', groups: Object.freeze([
      Object.freeze({ title: 'Em casa', place: 'home', stickers: Object.freeze(['house-gabi']) }),
      Object.freeze({ title: 'Na escola', place: 'school', stickers: Object.freeze(['school-teacher', 'school-classmate']) }),
      Object.freeze({ title: 'No bairro', place: 'hood', stickers: Object.freeze(['hood-play', 'hood-friend', 'hood-detective', 'hood-neighbor']) }),
      Object.freeze({ title: 'Nos passeios', place: 'farm', stickers: Object.freeze(['hood-farmer', 'hood-zoo']) }),
    ]) }),
    Object.freeze({ title: 'Coisas do dia', groups: Object.freeze([
      Object.freeze({ title: 'Em casa', place: 'home', stickers: Object.freeze(['house-alarm', 'house-sink', 'house-table', 'house-backpack', 'house-sofa', 'house-bed']) }),
      Object.freeze({ title: 'No bairro', place: 'hood', stickers: Object.freeze(['hood-bench', 'hood-farm-sign', 'hood-river']) }),
    ]) }),
    Object.freeze({ title: 'Animais', groups: Object.freeze([
      Object.freeze({ title: 'Em casa', place: 'home', stickers: Object.freeze(['house-dog', 'house-cat']) }),
      Object.freeze({ title: 'Na fazendinha', place: 'farm', stickers: Object.freeze(['hood-animal-cow', 'hood-animal-horse', 'hood-animal-chicken', 'hood-animal-duck']) }),
      Object.freeze({ title: 'No zoológico', place: 'zoo', stickers: Object.freeze(['hood-animal-lion', 'hood-animal-elephant', 'hood-animal-giraffe', 'hood-animal-monkey']) }),
      Object.freeze({ title: 'No rio', place: 'river', stickers: Object.freeze(['hood-animal-fish', 'hood-animal-turtle']) }),
    ]) }),
  ]),
  /** Tarefas das atividades de cena da Rotina → lugares do mapa da casa. */
  questBindings: Object.freeze({
    'routine-scene-wake': { alarm: 'house-alarm', curtain: 'house-window', getUp: 'house-bed' },
    'routine-scene-bedtime': { toys: 'house-toys', curtain: 'house-window', bed: 'house-bed', lamp: 'house-lamp' },
    // Pistas do Davi: onde fica a lupa de cada pista (bloco do bairro, na ordem das pistas) e o
    // nome do lugar no cartão. Lugares que a criança já conhece, longe do Davi; se o bloco estiver
    // ocupado, a lupa fica no bloco livre mais perto.
    'emotions-investigate-lost-toy': { clues: [{ x: 22, y: 24, where: 'Na praça' }, { x: 47, y: 9, where: 'Na escola' }, { x: 16, y: 12, where: 'Na casa da Lia' }] },
    'emotions-investigate-loud-noise': { clues: [{ x: 8, y: 12, where: 'Na casa do Noa' }, { x: 36, y: 25, where: 'No parquinho' }, { x: 14, y: 27, where: 'Perto da fazendinha' }] },
    'emotions-investigate-surprise-party': { clues: [{ x: 35, y: 10, where: 'Perto da escola' }, { x: 31, y: 24, where: 'No parquinho' }, { x: 28, y: 36, where: 'Perto da Bia' }] },
    'emotions-investigate-music': { clues: [{ x: 9, y: 12, where: 'Na casa do Noa' }, { x: 24, y: 20, where: 'Na praça' }, { x: 44, y: 27, where: 'Perto do zoológico' }] },
  }),
  /** Noa no balão ao lado do mapa: o mesmo rosto em pixel art da caixa de fala (38×38). */
  companion: Object.freeze({
    name: 'Noa',
    poses: Object.freeze({
      neutral: 'assets/images/world/faces/noa.png',
      happy: 'assets/images/world/faces/noa.png',
      thinking: 'assets/images/world/faces/noa.png',
    }),
  }),
  texts: Object.freeze({
    loading: 'Preparando o mundo…',
    error: 'Não foi possível abrir o jogo. Atualize a página para tentar de novo.',
    stageLabel: '{place}, visto de cima. Use as setas para Noa andar e Enter para usar o que está perto.',
    greeting: 'Oi! Eu sou o Noa. Vamos explorar juntos? Toque no chão para eu andar.',
    howTo: 'Toque no chão para Noa andar. Toque em uma pessoa ou objeto para Noa ir até lá.',
    stars: 'Estrelas: {completed} de {total}',
    nearNothing: 'Chegue perto de uma pessoa ou objeto com um balão.',
    nearSpot: 'Perto de você: {label}',
    start: 'Começar',
    goTo: 'Ir até: {label}',
    notNear: 'Chegue mais perto de alguma coisa para usar.',
    animalSays: '{name}: "{sound}" {fact}',
    animalQuiet: '{name}. {sound} {fact}',
    menu: 'Tela inicial',
    next: {
      button: 'Próximo passo',
      here: 'Próximo passo: {label}. Vamos até lá!',
      elsewhere: 'Próximo passo: {label} ({place}). Primeiro, vamos {door}.',
      allDone: 'Você já fez todos os desafios! Pode jogar de novo onde quiser.',
    },
    menuTiles: {
      navLabel: 'Menu do jogo',
      close: 'Voltar ao jogo',
      badge: '{completed}/{total}',
      agenda: { label: 'Agenda', title: 'Agenda do dia' },
      album: { label: 'Álbum', title: 'Álbum de figurinhas' },
      places: { label: 'Ir até', title: 'Ir até um lugar' },
    },
    agenda: {
      summary: 'Feitos: {completed} de {total}',
      done: 'Feito',
      now: 'Agora',
    },
    album: {
      summary: 'Figurinhas: {completed} de {total}',
      intro: 'Cada desafio feito e cada animal encontrado no mapa vira uma figurinha.',
      pagesLabel: 'Páginas do álbum',
      page: '{title} ({completed} de {total})',
      tabCount: '{completed}/{total}',
      group: '{completed} de {total}',
      earned: 'Colada',
      hintChallenge: 'Faça um desafio',
      hintAnimal: 'Encontre no mapa',
      earnedLabel: 'Figurinha {number}: {label} — colada',
      emptyLabel: 'Figurinha {number}: {label} — ainda vazia: {hint}',
      newSticker: 'Nova figurinha no álbum: {label}!',
    },
    title: {
      heading: 'Bairro do Noa',
      subtitle: 'Explore a casa, o bairro e a escola junto com o Noa.',
      imageAlt: 'Noa e Gabi num gramado com árvores e flores, junto com um cachorro e um gato.',
      continue: 'Continuar',
      continueInfo: 'Noa está em: {place} · Estrelas: {completed} de {total}',
      newGame: 'Novo jogo',
      options: 'Opções',
      help: 'Como jogar',
      confirmTitle: 'Começar um novo jogo?',
      confirmText: 'As estrelas, as figurinhas e o lugar onde o Noa estava vão ser apagados. As opções continuam iguais.',
      confirmYes: 'Sim, começar do zero',
      confirmNo: 'Não, voltar',
    },
    challenge: {
      progress: 'Atividades feitas aqui: {completed} de {total}',
      back: 'Voltar a explorar',
      finish: 'Voltar a explorar',
      allDone: 'Você já fez tudo aqui! Esta é para fazer de novo, se quiser.',
    },
    quest: {
      conversation: 'Conversa',
      answers: 'Respostas',
      continue: 'Continuar',
      stop: 'Parar o desafio',
      stopTalk: 'Sair da conversa', // conversa fora de missão (no parquinho)
      goal: 'Objetivo do desafio',
      checklist: 'O que falta',
      done: 'Conseguimos! Você ganhou uma estrela.',
      stopped: 'Tudo bem, paramos. Você pode voltar quando quiser.',
      finished: 'Desafio feito! Vamos explorar mais?',
      alreadyFound: 'Esse já foi. Vamos procurar o que falta?',
      notThis: 'Agora estamos fazendo o desafio. Você pode parar quando quiser.',
      carrying: 'Carregando: {label}',
      goTo: 'Ir até: {label}',
      pick: 'Pegar: {label}',
      placeOn: 'Pôr em: {label}',
      pickOther: 'Escolher outra peça',
      holdingPiece: 'Você pegou: {label}. Agora escolha onde pôr.',
      bringTo: 'Levar até: {label}',
      now: 'Agora',
      nowPick: 'Toque em um item para o Noa pegar.',
      nowFind: 'Toque em um cartão para o Noa ir até lá.',
      pickShort: 'Pegar',
      inHand: 'Na mão',
      deliveredShort: 'Já levei',
      deliveredCount: 'Levados: {done} de {total}',
      goShort: 'Ir até',
      foundShort: 'Já achei',
      foundCount: 'Achados: {done} de {total}',
      bringSomething: 'Primeiro, pegue um item no chão e traga até aqui.',
      bringFood: 'Primeiro, pegue uma comida no chão e traga até aqui.',
      whatNext: 'O que vem em {n}º lugar?',
      packed: '{label} está na mochila.',
      putInBag: 'Pôr na mochila: {label}',
      putOnBoard: 'Pôr no quadro: {label}',
      onBoard: '{n}º: {label}.',
      boardGoal: 'Monte o quadro da rotina: arraste os cartões até o quadro, na ordem.',
      cluesIntro: 'As lupas estão em lugares diferentes do bairro. Cada lupa tira uma tampa da foto.',
      findClues: 'Ache as lupas pelo bairro',
      clueCard: 'Lupa {n} · {where}',
      clueCardShort: 'Lupa {n}',
      clueZoom: 'De perto: {label}',
      clueFound: 'Pista {n}! {text}',
      cluesCount: 'Pistas: {done} de {total}',
      nowClues: 'Toque em uma lupa para o Noa ir até ela.',
      nowReturn: 'Volte até {label} para contar o que você descobriu.',
      cluesDone: 'Você achou as pistas!',
      cluePhoto: 'Foto da história. Partes cobertas: {left}.',
      cluePhotoDone: 'Foto da história, inteira.',
      clueCover: 'Tampa {n}',
      photoIntro: 'Esta é uma foto de {name}.',
      howFeels: '{name}: {situation} Como {name} se sente?',
      calmCorner: 'Vamos montar um cantinho da calma aqui no banco? Os objetos estão no chão.',
      calmCornerGoal: 'Leve até o banco o que ajuda a ficar calmo',
      exploreIntro: 'Vamos conhecer os animais daqui? Ande até cada um.',
      exploreMore: 'Agora vamos conhecer os outros animais daqui? Ande até cada um.',
      foundAnimal: 'Achei: {name}!',
      whoMakesSound: 'Quem faz "{sound}"? Ande até esse animal.',
      whoMakesSoundHere: 'Quem faz "{sound}"? Escolha o animal.',
      feedIntro: 'Hora de comer! As comidas estão no chão. Leve a comida certa até: {name}.',
      feedGoal: 'Leve a comida certa até: {name}',
      whereLives: 'Onde vive: {name}?',
      livesThere: 'Isso! {name}: {place}.',
      sentencePart: '{sentence} — escolha: {label}.',
      sentenceDone: 'Minha frase: {sentence}',
      whereHelps: 'Em que situação o cartão "{label}" ajuda?',
      helpsThere: 'Isso! "{card}" ajuda quando: {situation}.',
    },
  }),
});
