/**
 * Cena Phaser do Bairro do Noa: desenha o mapa atual, Noa andando livremente,
 * lugares com marcadores de desafio e portas para outros mapas.
 *
 * Nenhum texto é desenhado aqui; a tela (js/games/world.js) recebe os avisos
 * (`onMapChange`, `onNearChange`, `onArrive`) e mostra falas e botões em HTML.
 */

import { ATLAS_SRC, TILE_SIZE } from '../../data/world/atlas.js';
import { findPath, neighborsOf, directionBetween, sameTile, feetPoint, tileOf, centerOf } from './grid.js';
import { createMapModel } from './mapModel.js';
import { createFreeWalker } from './freeWalker.js';
import { createMapView, ATLAS_KEY } from './mapView.js';
import { registerAtlasFrames, followWithCamera, slideCameraInset, fadeOutThen, trackHover } from './worldCamera.js';
import { createQuestObjects } from './questObjects.js';
import { isGateOpen } from './gates.js';
import { createRides } from './rides.js';

const MAX_STEP_MS = 100;  // evita saltos depois de uma pausa da aba
const REACH = 10;         // pixels entre os pés de Noa e o lugar para valer "perto"

/**
 * @param {Object} options
 * @param {Object} options.data      worldData (js/data/world/world.js)
 * @param {{ map: string, x: number, y: number, facing: string }} options.state  onde Noa começa
 * @param {(spot: Object) => 'todo'|'done'|null} options.statusOf  marcador do lugar
 * @param {(map: Object) => void} options.onMapChange
 * @param {(spot: Object|null) => void} options.onNearChange
 * @param {(spot: Object) => void} options.onArrive  Noa chegou num lugar (toque, botão ou Enter)
 */
export function createWorldScene({ data, state, statusOf, onMapChange, onNearChange, onArrive }) {
  let current = { ...state };
  const used = new Set();
  const removed = new Set();
  let scene = null;
  let model = null;
  let walker = null;
  let bottomInset = 0; // parte de baixo da cena coberta pela caixa de conversa
  let view = null;
  let near = null;
  let focus = null;   // lugar escolhido (toque, botão ou Enter): vale como "perto" enquanto Noa está parado
  let hovered = null;
  let lastTile = null;
  let lastTime = 0;
  let changingMap = false;
  let doorsLocked = false;
  let rides = null;   // balanço e gangorra (rides.js)
  const questObjects = createQuestObjects({ scene: () => scene, model: () => model, view: () => view, walker: () => walker });

  const isReduced = () => scene?.registry.get('reduceMotion') === true;
  const map = () => data.maps[current.map];
  const spotOf = (id) => model?.spots.find((spot) => spot.id === id) ?? null;

  function walkTo(isGoal, finalPoint, onEnd) {
    const path = findPath(tileOf(feetPoint(walker.position)), isGoal, model.isWalkable);
    if (!path) return;
    const points = path.map(centerOf);
    if (finalPoint) points.push(finalPoint);
    walker.follow(points, onEnd);
  }

  function arriveAt(spot) {
    const here = tileOf(feetPoint(walker.position));
    const cell = spot.cells.find((item) => neighborsOf(here).some((tile) => sameTile(tile, item))) ?? spot.cells[0];
    if (!sameTile(cell, here)) {
      walker.face(directionBetween(here, cell));
      view?.face(spot, directionBetween(cell, here)); // a pessoa olha para o Noa
    }
    focus = spot;
    onArrive(spot);
  }

  function goToSpot(spot) {
    if (model.distanceToSpot(spot, feetPoint(walker.position)) <= REACH) { arriveAt(spot); return; }
    const isBeside = (tile) => spot.cells.some((cell) => neighborsOf(tile).some((item) => sameTile(item, cell)));
    walkTo(isBeside, null, () => arriveAt(spot));
  }

  function handleTap(pointer) {
    const tile = tileOf({ x: pointer.worldX, y: pointer.worldY });
    if (!model.inside(tile) || changingMap) return;
    const spot = model.spotAt(tile);
    if (spot) { goToSpot(spot); return; }
    if (model.isWalkable(tile)) {
      const y = Math.min(Math.max(pointer.worldY, tile.y * TILE_SIZE + 7), tile.y * TILE_SIZE + 15);
      walkTo((item) => sameTile(item, tile), { x: pointer.worldX, y }, null);
    } else {
      walkTo((item) => neighborsOf(tile).some((beside) => sameTile(beside, item)), null, null);
    }
  }

  function changeMap(door) {
    changingMap = true;
    current = { map: door.to, ...door.spawn, facing: door.facing };
    fadeOutThen(scene, isReduced(), () => scene.scene.restart());
  }

  function updateNear() {
    // Lugares vizinhos (cama e despertador): vale o que a criança escolheu, não o mais próximo dos pés.
    if (walker.isMoving || (focus && removed.has(focus.id))) focus = null;
    const next = walker.isMoving ? null : focus ?? model.nearestSpot(feetPoint(walker.position), REACH);
    if (next !== near) { near = next; onNearChange(near); }
  }

  /** Tira um lugar do mapa (deixa de bloquear e de contar como "perto"). */
  function removeSpot(spot) {
    removed.add(spot.id);
    if (near === spot) { near = null; onNearChange(null); }
  }

  function createScene() {
    return {
      key: 'world',
      preload() {
        if (!this.textures.exists(ATLAS_KEY)) this.load.image(ATLAS_KEY, ATLAS_SRC);
      },
      create() {
        scene = this;
        registerAtlasFrames(this);
        changingMap = false;
        near = null;
        focus = null;
        hovered = null;
        questObjects.reset();
        // Caminhos já abertos (gates.js) somem do mapa.
        map().spots.forEach((spot) => { if (spot.gate && isGateOpen(spot.gate)) removed.add(spot.id); });
        model = createMapModel(map(), (id) => removed.has(id));
        view = createMapView(this, { map: map(), model, used, removed, statusOf });

        // Se o lugar salvo estiver ocupado (ex.: um objeto voltou), começa no bloco livre mais perto.
        if (!model.isWalkable(current)) Object.assign(current, findPath(current, model.isWalkable, model.inside)?.pop() ?? data.start);
        const start = centerOf(current);
        walker = createFreeWalker(this, {
          position: { x: start.x, y: start.y + 2 }, facing: current.facing, isReduced,
          isBlockedAt: (x, y) => !model.isWalkable(tileOf({ x, y })),
        });
        lastTile = tileOf(feetPoint(walker.position));
        rides = createRides(this, { view, walker, isReduced });

        followWithCamera(this, { model, background: map().background, target: walker.sprite, reduced: isReduced(), inset: bottomInset });
        trackHover(this, model, (spot) => { hovered = spot; });
        this.input.on('pointerdown', handleTap);
        onMapChange(map());
        onNearChange(null);
      },
      update() {
        const now = performance.now();
        if (!changingMap) walker.update(Math.min(now - (lastTime || now), MAX_STEP_MS));
        lastTime = now;
        if (rides.isPlaying && walker.isMoving) rides.stop(); // a criança mexeu o Noa: ele desce do brinquedo
        const tile = tileOf(feetPoint(walker.position));
        if (!changingMap && !sameTile(tile, lastTile)) {
          lastTile = tile;
          const door = doorsLocked ? null : model.doorAt(tile);
          if (door) { changeMap(door); return; }
        }
        questObjects.update();
        updateNear();
        view.drawHighlight(hovered ?? near);
        view.animate(now, isReduced(), near?.id);
      },
    };
  }

  return {
    createScene,
    goToSpot(id) {
      const spot = spotOf(id);
      if (spot && !changingMap) goToSpot(spot);
    },
    goToDoor(index) {
      const door = map().doors[index];
      if (door && model && !changingMap) walkTo((tile) => sameTile(tile, door), null, null);
    },
    setDirection(x, y) { walker?.hold(x, y); },
    /** O Noa brinca no brinquedo do lugar (balanço, gangorra: rides.js). @returns {boolean} */
    ride(id) {
      const spot = spotOf(id);
      return Boolean(spot && rides && !changingMap && rides.play(spot));
    },
    stopRide() { rides?.stop(); },
    /** Usa o lugar perto de Noa. @returns {boolean} false se nada estiver perto */
    useNearest() {
      if (near) arriveAt(near);
      return Boolean(near);
    },
    /** Primeiro uso: troca a imagem (usedArt) ou tira o objeto do mapa (removeOnUse). */
    markUsed(id) {
      const spot = spotOf(id);
      if (!spot || used.has(id)) return;
      used.add(id);
      view.showUsed(spot);
      if (spot.removeOnUse) removeSpot(spot);
    },
    isUsed: (id) => used.has(id),
    /** Caminho resolvido: o lugar que bloqueava some (a ponte inteira aparece embaixo). */
    openGate(id) {
      const spot = spotOf(id);
      if (spot) { view.showUsed({ ...spot, removeOnUse: true }); removeSpot(spot); }
    },
    /** Objetos de missão (itens, pistas, item carregado). */
    quest: questObjects,
    /** Durante uma missão, as portas não trocam de mapa. */
    lockDoors(locked) { doorsLocked = locked; },
    spotById: spotOf,
    spotsWhere: (test) => model?.spots.filter(test) ?? [],
    freeCellsNear: (origin, count) => model?.freeCellsNear(origin, count, { avoid: walker ? [tileOf(feetPoint(walker.position))] : [] }) ?? [],
    refreshMarkers() { view?.refreshMarkers(); },
    /** Ganhou estrela neste lugar: a estrela sobe do marcador (mapView.celebrate). */
    celebrate(id) { view?.celebrate(id); },
    /** A caixa de conversa cobre `inset` pixels do jogo embaixo: a câmera sobe (worldCamera.js). */
    setBottomInset(inset) { bottomInset = inset; if (scene && model) slideCameraInset(scene, model, inset, isReduced()); },
    pause() { walker?.hold(0, 0); scene?.scene.pause(); },
    resume() { scene?.scene.resume(); },
    /** Onde Noa está (para salvar e voltar depois). */
    getState() {
      if (!walker) return current;
      const tile = tileOf(feetPoint(walker.position));
      return { map: current.map, x: tile.x, y: tile.y, facing: walker.facing };
    },
  };
}
