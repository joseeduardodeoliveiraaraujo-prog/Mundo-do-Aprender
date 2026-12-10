/**
 * Jogo "Bairro do Noa": a tela principal do Mundo do Aprender.
 *
 * Noa anda livremente pela casa, pelo bairro e pela escola. Lugares com balão
 * têm desafios que acontecem no próprio mapa (./world/quest/): conversas de
 * RPG, procurar coisas, pegar e levar itens, ou uma cena de perto
 * (./world/closeup/) em que a criança faz cada passo com as mãos. O que não vira missão abre na
 * mesa sobre o mapa. O mapa é desenhado pelo Phaser; falas e botões em HTML.
 *
 * Formas de jogar, todas completas: tocar no mapa; setas/WASD e Enter;
 * botões "Ir até um lugar" e "Começar".
 *
 * Tela: barra do jogo no topo (lugar, estrelas, sons, Cantinho da calma, tela inicial);
 * mapa; ao lado (ou embaixo, no celular) a fala do Noa, o que fazer agora e o menu do jogo.
 */

import { el } from '../components/dom.js';
import { createButton, createLinkButton } from '../components/button.js';
import { createGameStage } from '../components/gameStage.js';
import { createCompanion } from '../components/companion.js';
import { createSoundToggle } from '../components/soundToggle.js';
import { fillTemplate } from '../components/text.js';
import { createIcon } from '../components/icons.js';
import { worldData } from '../data/world/world.js';
import { closeups } from '../data/world/closeups/index.js';
import { TILE_SIZE } from '../data/world/atlas.js';
import { createWorldScene } from './world/worldScene.js';
import { createStarCounter } from './world/starCounter.js';
import { openChallenge, challengeProgress, nextActivity } from './world/challengePanel.js';
import { bindWorldKeys } from './world/keyboard.js';
import { loadWorldState, saveWorldState } from './world/worldState.js';
import { createDialogBox } from './world/quest/dialogBox.js';
import { watchDialogInset } from './world/dialogInset.js';
import { createQuestHud } from './world/quest/questHud.js';
import { createQuestRunner } from './world/quest/questRunner.js';
import { buildQuest } from './world/quest/adapters/index.js';
import { animalLine, animalSound } from './world/quest/adapters/animals.js';
import { speakerOf, NOA } from './world/quest/adapters/common.js';
import { createCloseup, createCloseupHost } from './world/closeup/closeup.js';
import { buildGateQuest } from './world/gateQuest.js';
import { createNextStepButton } from './world/nextStep.js';
import { createWorldMenu } from './world/worldMenu.js';
import { meetAnimal, hasSticker } from './world/albumState.js';
import { createCalmCorner } from './world/calmCorner.js';
import { calmCornerData } from '../data/world/calmCorner.js';
import { playEffect } from '../soundEffects.js';

const { texts } = worldData;

/** O que Noa diz ao chegar num lugar fora de uma missão. */
function promptOf(spot, firstUse) {
  if (spot.animal && !spot.challenge) return animalLine(spot.animal, texts);
  return !firstUse && spot.donePrompt ? spot.donePrompt : spot.prompt;
}

export function render(view) {
  const place = el('h1', { className: 'world__place' });
  const stars = createStarCounter(texts.stars);
  const soundToggle = createSoundToggle();
  const companion = createCompanion({ character: worldData.companion, mood: 'happy' });
  const nearText = el('p', { className: 'world__near', text: texts.nearNothing });
  const startButton = createButton({ label: texts.start, variant: 'module', icon: 'arrowRight', iconPosition: 'end', onClick: () => startChallenge() });
  const board = el('div', { className: 'world__board', attrs: { hidden: true } });
  let near = null;
  let selected = null;
  let playing = null; // lugar do desafio aberto (para a estrela subir dele)
  let hadSticker = true; // o lugar do desafio já tinha figurinha no álbum?

  /** Lugar com algo para fazer: desafio de um módulo ou caminho fechado (quebra-cabeça). */
  const hasTask = (spot) => Boolean(spot?.challenge || spot?.gate);
  const statusOf = (spot) => {
    if (spot?.gate) return 'todo';
    if (!spot?.challenge) return null;
    const { completed, total } = challengeProgress(spot.challenge);
    return completed === total ? 'done' : 'todo';
  };

  const world = createWorldScene({
    data: worldData,
    state: loadWorldState(worldData),
    statusOf,
    onMapChange: (map) => {
      if (place.textContent && place.textContent !== map.name) { companion.show(map.welcome, 'happy'); playEffect('door'); }
      place.textContent = map.name;
      stage.surface.setAttribute('aria-label', fillTemplate(texts.stageLabel, { place: map.name }));
      menu.showPlaces(map);
      saveWorldState(world.getState(), worldData.version);
    },
    onNearChange: (spot) => {
      near = spot;
      if (spot !== selected) selected = null;
      nearText.textContent = spot ? fillTemplate(texts.nearSpot, spot) : texts.nearNothing;
      startButton.hidden = !hasTask(spot) || runner.isActive;
    },
    onArrive: (spot) => {
      const newAnimal = Boolean(spot.animal) && meetAnimal(spot.animal); // figurinha do animal
      if (newAnimal) menu.refresh();
      if (runner.handleArrive(spot)) return;
      if (hasTask(spot) && selected === spot) { startChallenge(); return; }
      selected = spot;
      const firstUse = !world.isUsed(spot.id);
      world.markUsed(spot.id);
      // Quem fala é a pessoa do lugar: o balão mostra o rosto e o nome dela.
      const who = speakerOf(spot);
      const sound = spot.animal && !spot.challenge ? animalSound(spot.animal) : null;
      const line = promptOf(spot, firstUse);
      if (spot.ride && !runner.isActive) { startRide(spot, line); return; } // balanço e gangorra
      companion.say(newAnimal ? `${line} ${fillTemplate(texts.album.newSticker, spot)}` : line, 'happy', who === NOA ? null : { name: who.name, image: who.face }, sound);
    },
  });

  const nextButton = createNextStepButton({
    data: worldData, world, companion, texts: texts.next, isBusy: () => runner.isActive || dialog.isOpen || !board.hidden || closeup.isOpen,
  });
  const menu = createWorldMenu({ data: worldData, world, texts });
  // Pausa a qualquer momento; ao fechar, o mapa só volta se nenhuma cena ou mesa estiver aberta.
  const calm = createCalmCorner({
    texts: calmCornerData, onOpen: () => world.pause(), onClose: () => { if (!closeup.isOpen && board.hidden) world.resume(); },
  });

  // Câmera mais longe em telas largas (worldData.views).
  const camera = worldData.views.filter(({ minWidth }) => window.innerWidth >= minWidth).at(-1);
  const stage = createGameStage({
    width: camera.cols * TILE_SIZE,
    height: camera.rows * TILE_SIZE,
    label: texts.stageLabel,
    texts,
    interactive: true,
    pixelArt: true,
    createScene: world.createScene,
  });

  const afterChallenge = (message) => {
    selected = null;
    menu.showPlaces(worldData.maps[world.getState().map]);
    world.refreshMarkers();
    if (stars.refresh()) { playEffect('star'); if (playing) world.celebrate(playing.id); } // ganhou estrela: ela sobe do lugar
    startButton.hidden = !hasTask(near);
    nextButton.hidden = false;
    menu.refresh();
    const sticker = playing && !hadSticker && hasSticker(playing); // primeira atividade feita aqui
    companion.show(sticker ? `${message} ${fillTemplate(texts.album.newSticker, playing)}` : message, 'happy');
    stage.surface.focus({ preventScroll: true });
  };
  // Fora de uma missão, a caixa de conversa só abre no parquinho (startRide): "Parar" fecha a conversa.
  const dialog = createDialogBox({ texts: texts.quest, onStop: () => (runner.isActive ? runner.stop() : dialog.cancel()) });
  const hud = createQuestHud({ texts: texts.quest, onStop: () => runner.stop() });
  const closeupHost = createCloseupHost();
  const closeup = createCloseup({
    host: closeupHost, hud, texts, onOpen: () => world.pause(), onClose: () => world.resume(),
  });
  const runner = createQuestRunner({
    world, dialog, hud, closeup, texts: texts.quest,
    onEnd: (completed) => {
      explore.classList.remove('world__explore--quest');
      afterChallenge(completed ? texts.quest.finished : texts.quest.stopped);
    },
  });
  /** Durante a missão, o painel de objetivo fica sozinho na coluna ao lado do mapa (world.css). */
  const startQuest = (quest) => {
    world.stopRide();
    explore.classList.add('world__explore--quest');
    runner.start(quest);
  };

  /**
   * O Noa brinca no brinquedo (rides.js). Com alguém para brincar junto, ele pergunta antes,
   * na caixa de conversa, e a pessoa responde; cada fala espera "Continuar".
   */
  async function startRide(spot, line) {
    const { ask, answer, partner } = spot.ride;
    const friend = partner ? world.spotById(partner) : null;
    if (ask && friend) {
      world.pause();
      dialog.setStopLabel(true);
      const agreed = await dialog.say({ speaker: NOA, text: ask }) && await dialog.say({ speaker: speakerOf(friend), text: answer });
      dialog.hide();
      world.resume();
      stage.surface.focus({ preventScroll: true });
      if (!agreed) return;
    }
    world.ride(spot.id);
    companion.say(line, 'happy');
  }

  /** Começa o desafio do lugar: missão no mapa ou, se não houver tradução, a mesa sobre o mapa. */
  async function startChallenge() {
    const spot = hasTask(near) ? near : selected;
    playing = spot;
    if (!hasTask(spot) || runner.isActive || !board.hidden) return;
    saveWorldState(world.getState(), worldData.version);
    startButton.hidden = true;
    hadSticker = hasSticker(spot);
    nextButton.hidden = true; // no desafio, o botão não teria o que fazer: some e volta no fim
    if (spot.gate) {
      const gate = buildGateQuest(spot, world);
      if (gate) startQuest(gate); else nextButton.hidden = false;
      return;
    }
    const pick = nextActivity(spot.challenge);
    const quest = buildQuest(pick.module.id, pick.activity, {
      spot, world, texts: { ...texts.quest, animalSays: texts.animalSays, animalQuiet: texts.animalQuiet },
      bindings: worldData.questBindings[pick.activity.id] ?? {},
      closeup: closeups[pick.activity.id],
    });
    if (quest) { startQuest(quest); return; }
    world.pause();
    board.hidden = false;
    await openChallenge({
      container: board, challenge: spot.challenge, pick, texts: texts.challenge,
      onClose: () => {
        board.hidden = true;
        world.resume();
        afterChallenge(texts.quest.finished);
      },
    });
  }

  // O mapa vem primeiro (no celular ele aparece logo no topo); em telas largas
  // a fala do Noa e os botões ficam numa coluna ao lado (world.css). O painel de
  // objetivo das missões fica nessa coluna, para não cobrir o mapa.
  const explore = el('div', { className: 'world__explore' }, [
    el('div', { className: 'world__play' }, [
      el('div', { className: 'world__screen' }, [stage.element, closeupHost, dialog.element, board]),
      el('p', { className: 'world__how-to', text: texts.howTo }),
    ]),
    el('div', { className: 'world__side' }, [
      hud.element,
      companion.element,
      el('div', { className: 'world__actions' }, [nearText, el('div', { className: 'world__buttons' }, [startButton, nextButton])]),
      menu.element,
    ]),
  ]);

  const unbindKeys = bindWorldKeys(stage.surface, {
    onDirection: (x, y) => world.setDirection(x, y),
    onUse: () => {
      if (!runner.isActive && hasTask(near) && selected === near) startChallenge();
      else if (!world.useNearest()) companion.say(texts.notNear, 'thinking');
    },
    isActive: () => !dialog.isOpen && board.hidden && !closeup.isOpen,
  });
  const unwatchInset = watchDialogInset({
    stage: stage.element, panels: [dialog.element], gameHeight: camera.rows * TILE_SIZE, onChange: (inset) => world.setBottomInset(inset),
  });
  const save = () => saveWorldState(world.getState(), worldData.version);
  window.addEventListener('pagehide', save);

  view.append(el('section', { className: 'world', dataset: { module: 'routine' } }, [
    el('div', { className: 'world__top' }, [
      el('div', { className: 'world__status' }, [place, el('div', { className: 'world__star-chip' }, [createIcon('star'), stars.element])]),
      el('div', { className: 'world__hud' }, [
        soundToggle.element, calm.button,
        createLinkButton({ href: '#/', label: texts.menu, variant: 'ghost', icon: 'arrowLeft', className: 'world__menu' }),
      ]),
    ]),
    explore,
    calm.dialog,
    ...menu.dialogs,
  ]));
  startButton.hidden = true;
  place.textContent = worldData.maps[loadWorldState(worldData).map].name;
  stars.refresh();
  companion.show(texts.greeting, 'happy');

  return () => {
    calm.close();
    menu.close();
    runner.stop();
    save();
    window.removeEventListener('pagehide', save);
    unbindKeys();
    unwatchInset();
    soundToggle.destroy();
    stage.destroy();
  };
}
