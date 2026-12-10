/**
 * Desenho de um mapa do mundo na cena Phaser: chão com encaixe automático,
 * casas, cercas, objetos, lugares, sombras, marcadores de desafio e destaque.
 *
 * Profundidade: o chão fica embaixo; objetos, pessoas e Noa são ordenados pela
 * linha de baixo (quem está mais abaixo na tela aparece na frente). Assim Noa
 * passa atrás das copas das árvores e na frente dos troncos.
 */

import { TILE_SIZE, ATLAS_FRAMES } from '../../data/world/atlas.js';
import { terrainPiece, roomPiece, fencePiece, variantOf } from './autotile.js';
import { sizeOf, fenceCells } from './mapModel.js';
import { createSelection } from './selection.js';
import { createAmbient } from './ambient.js';
import { celebrateStar } from './celebration.js';

export const ATLAS_KEY = 'world-atlas';
const TERRAINS = ['grass', 'dirt'];
const CENTER_VARIANTS = Object.freeze({
  grass: ['grass9C', 'grass9C', 'grass9C', 'grass9C', 'grassVar0', 'grassVar1', 'grassVar2', 'grassVar3', 'grassVar4', 'grassVar5', 'grassVar6', 'grassVar7', 'grassVar8'],
  dirt: ['dirt9C', 'dirt9C', 'dirt9C', 'dirtVar0', 'dirtVar1', 'dirtVar2', 'dirtVar3', 'dirtVar4', 'dirtVar5'],
  sand: ['sand9C'],
});
const DEPTH = Object.freeze({ base: 0, terrain: 1, flat: 3, marker: 100000, highlight: 100001 });
const MARKER_OFFSET = 11;

/** Pessoas e animais ganham sombra no chão (menos o peixe, que está debaixo da água). */
const hasShadow = (spot) => spot.art?.startsWith('person') || (Boolean(spot.animal) && spot.animal !== 'fish');

/**
 * @param {Object} scene  cena Phaser (com o atlas carregado)
 * @param {Object} options
 * @param {Object} options.map
 * @param {Object} options.model  createMapModel(map)
 * @param {Set<string>} options.used     lugares já usados (mostram `usedArt`)
 * @param {Set<string>} options.removed  lugares que sumiram
 * @param {(spot: Object) => 'todo'|'done'|null} options.statusOf
 */
export function createMapView(scene, { map, model, used, removed, statusOf }) {
  const image = (name, px, py, depth) => scene.add.image(px, py, ATLAS_KEY, name).setOrigin(0).setDepth(depth);
  const spotImages = new Map();
  const markers = new Map();
  const ambient = createAmbient(); // vento nas copas, pessoas e animais (ambient.js)
  const selection = createSelection(scene, { pictureOf: (id) => spotImages.get(id)?.[0], depth: DEPTH.highlight });
  const { cols, rows } = model;

  /**
   * Imagem com a base alinhada embaixo dos seus blocos; devolve [imagem, profundidade, tamanho].
   * `lift` sobe a imagem alguns pixels (ex.: despertador em cima do criado-mudo).
   */
  function placeArt(art, x, y, { flat = false, lift = 0 } = {}) {
    const size = sizeOf(art);
    const bottom = (y + size.rows) * TILE_SIZE;
    const depth = flat ? DEPTH.flat : bottom + (lift ? 0.2 : 0);
    return [image(art, x * TILE_SIZE + (size.cols * TILE_SIZE - size.w) / 2, bottom - size.h - lift, depth), depth, size];
  }

  // ---------- Chão ----------
  const hasTerrain = (terrain, x, y) => (
    x >= 0 && y >= 0 && x < cols && y < rows && (map.legend[map.ground[y][x]].terrains ?? []).includes(terrain));
  map.ground.forEach((line, y) => [...line].forEach((char, x) => {
    const legend = map.legend[char];
    const px = x * TILE_SIZE;
    const py = y * TILE_SIZE;
    if (map.base) image(map.base, px, py, DEPTH.base);
    if (legend.room) image(roomPiece(x, y, cols, rows), px, py, DEPTH.base);
    if (legend.floor) image(legend.floor, px, py, DEPTH.base);
    (legend.terrains ?? []).forEach((terrain, index) => {
      let piece = terrainPiece(terrain, {
        up: hasTerrain(terrain, x, y - 1), down: hasTerrain(terrain, x, y + 1),
        left: hasTerrain(terrain, x - 1, y), right: hasTerrain(terrain, x + 1, y),
      });
      if (piece === `${terrain}9C`) piece = CENTER_VARIANTS[terrain][variantOf(x, y, CENTER_VARIANTS[terrain].length)];
      image(piece, px, py, DEPTH.terrain + index * 0.1);
    });
    // `tile` pode ser uma lista de variações (ex.: pedras do caminho), escolhida pela posição.
    const tile = Array.isArray(legend.tile) ? legend.tile[variantOf(x, y, legend.tile.length)] : legend.tile;
    if (tile) image(tile, px, py, DEPTH.terrain + 0.5);
  }));

  // ---------- Casas vistas de fora ----------
  // Com `art`, a casa é uma imagem só (tools/atlas/buildings.py), com a base embaixo da casa;
  // sem `art`, é montada com o telhado em 9 pedaços + parede com porta.
  (map.buildings ?? []).forEach(({ x, y, w, h, door, art }) => {
    const depth = (y + h) * TILE_SIZE;
    if (art && ATLAS_FRAMES[art]) {
      const [, , width, height] = ATLAS_FRAMES[art];
      image(art, x * TILE_SIZE + (w * TILE_SIZE - width) / 2, depth - height, depth);
      return;
    }
    for (let row = 0; row < h - 1; row += 1) {
      const r = row === 0 ? 'T' : row === h - 2 ? 'B' : '';
      for (let col = 0; col < w; col += 1) {
        const c = col === 0 ? 'L' : col === w - 1 ? 'R' : '';
        image(`roof${r + c || 'C'}`, (x + col) * TILE_SIZE, (y + row) * TILE_SIZE, depth);
      }
    }
    for (let col = 0; col < w; col += 1) {
      const px = (x + col) * TILE_SIZE;
      const py = (y + h - 1) * TILE_SIZE;
      image(Math.abs(col - door) === 1 ? 'frontWindow' : 'frontWall', px, py, depth);
      if (col === door) image('door', px, py, depth + 0.1);
    }
  });

  // ---------- Cercas ----------
  const fences = new Set((map.fences ?? []).flatMap(fenceCells).map(({ x, y }) => `${x},${y}`));
  fences.forEach((key) => {
    const [x, y] = key.split(',').map(Number);
    const piece = fencePiece({
      up: fences.has(`${x},${y - 1}`), down: fences.has(`${x},${y + 1}`),
      left: fences.has(`${x - 1},${y}`), right: fences.has(`${x + 1},${y}`),
    });
    image(piece, x * TILE_SIZE, y * TILE_SIZE, (y + 1) * TILE_SIZE);
  });

  // ---------- Objetos ----------
  (map.objects ?? []).forEach((item) => {
    const [picture] = placeArt(item.art, item.x, item.y, { flat: item.solid === 'none', lift: item.lift });
    ambient.add(picture, item.art);
  });

  // ---------- Lugares (pessoas, animais, móveis que Noa usa) ----------
  /** Desenha um lugar. Itens de missão podem usar uma figura carregada (imageKey) em vez do atlas. */
  function drawSpot(spot) {
    if (removed.has(spot.id) || (!spot.art && !spot.imageKey)) return;
    let picture;
    let depth;
    let size;
    if (spot.imageKey) {
      size = { cols: 1, rows: 1 };
      depth = (spot.y + 1) * TILE_SIZE;
      picture = scene.add.image(spot.x * TILE_SIZE, spot.y * TILE_SIZE, spot.imageKey)
        .setOrigin(0).setDisplaySize(TILE_SIZE, TILE_SIZE).setDepth(depth);
    } else {
      const art = used.has(spot.id) && spot.usedArt ? spot.usedArt : spot.art;
      [picture, depth, size] = placeArt(art, spot.x, spot.y, { lift: spot.lift });
    }
    const shown = [picture];
    if (hasShadow(spot) || spot.imageKey) {
      shown.push(image('shadow', spot.x * TILE_SIZE + (size.cols * TILE_SIZE - 12) / 2, depth - 5, depth - 0.5));
    }
    spotImages.set(spot.id, shown);
    if (spot.art?.startsWith('person')) ambient.addPerson(spot.id, picture, spot.art);
    if (spot.animal) ambient.addAnimal(spot.id, picture, spot.art);
    if (spot.challenge) {
      markers.set(spot.id, image('markTodo', spot.x * TILE_SIZE + (size.cols * TILE_SIZE - TILE_SIZE) / 2,
        picture.y - MARKER_OFFSET, DEPTH.marker));
    }
  }
  model.spots.forEach(drawSpot);

  function refreshMarkers() {
    markers.forEach((marker, id) => {
      const status = statusOf(model.spots.find((spot) => spot.id === id));
      marker.setVisible(Boolean(status));
      // Alto contraste: marcadores com contorno preto grosso (markTodoHc / markDoneHc).
      if (status) marker.setFrame(`${status === 'done' ? 'markDone' : 'markTodo'}${scene.registry.get('highContrast') ? 'Hc' : ''}`);
    });
  }

  refreshMarkers();
  // A criança pode ligar o alto contraste com o jogo aberto.
  scene.registry.events.on('changedata-highContrast', refreshMarkers);
  scene.events.once('shutdown', () => scene.registry.events.off('changedata-highContrast', refreshMarkers));

  return {
    refreshMarkers,
    drawSpot,
    /** Estrela ganha neste lugar: sobe do marcador (celebration.js). */
    celebrate(id) { if (markers.has(id)) celebrateStar(scene, markers.get(id)); },
    /** Movimento de ambiente (vento nas copas, pessoas olhando em volta); a cada quadro, pela cena. */
    animate: (time, reduced, quietId) => ambient.update(time, reduced, quietId),
    /** Imagem principal do lugar (ex.: o brinquedo que troca de quadro em rides.js). */
    pictureOf: (id) => spotImages.get(id)?.[0] ?? null,
    /** Esconde ou mostra o desenho de um lugar, com a sombra e o marcador (ex.: o Caio na gangorra). */
    setSpotVisible(id, visible) {
      spotImages.get(id)?.forEach((item) => item.setVisible(visible));
      if (!markers.has(id)) return;
      if (visible) refreshMarkers(); else markers.get(id).setVisible(false);
    },
    /** Apaga um lugar temporário da tela. */
    eraseSpot(id) {
      spotImages.get(id)?.forEach((item) => item.destroy());
      spotImages.delete(id);
    },
    /** Destaque do lugar (selection.js: contorno no desenho e um pulinho); null apaga. */
    drawHighlight(spot) {
      selection.show(spot && !removed.has(spot.id) ? spot : null);
    },
    /**
     * Uma pessoa vira para um lado (uma vez, sem animação): usa a pose
     * '<art>-up/left/right' do atlas; 'down' volta à pose de frente.
     */
    face(spot, direction) {
      const [picture] = spotImages.get(spot.id) ?? [];
      if (!picture || !spot.art?.startsWith('person')) return;
      const frame = direction === 'down' ? spot.art : `${spot.art}-${direction}`;
      if (ATLAS_FRAMES[frame]) picture.setFrame(frame);
    },
    /** Mostra o lugar usado: troca a imagem ou tira do mapa. */
    showUsed(spot) {
      const [picture, ...rest] = spotImages.get(spot.id) ?? [];
      if (!picture) return;
      if (spot.removeOnUse) [picture, ...rest].forEach((item) => item.destroy());
      else if (spot.usedArt) picture.setFrame(spot.usedArt);
    },
  };
}
