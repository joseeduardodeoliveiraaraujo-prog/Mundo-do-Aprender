/**
 * Leitura de um mapa do mundo (sem desenhar nada): o que bloqueia, onde ficam
 * as portas e os lugares que Noa usa. Formato dos dados: js/data/world/world.js.
 */

import { ATLAS_FRAMES, TILE_SIZE } from '../../data/world/atlas.js';
import { sameTile } from './grid.js';

const keyOf = ({ x, y }) => `${x},${y}`;
const STEPS = [[1, 0], [-1, 0], [0, 1], [0, -1]];
const PATH_WINDOW = 4; // blocos em volta onde se procura o desvio
/** Tentativas para espalhar itens de missão (freeCellsNear), da melhor para a mais simples. */
const PLACEMENT_TRIES = Object.freeze([
  { gap: 3, openOnly: true, crossGaps: false },
  { gap: 2, openOnly: false, crossGaps: false },
  { gap: 2, openOnly: false, crossGaps: true },
]);

/**
 * Pôr um objeto em `cell` deixa os caminhos em volta ligados? Os vizinhos livres
 * precisam continuar se alcançando sem passar por `cell` (desvio de até PATH_WINDOW
 * blocos). Assim um item no chão nunca fecha um corredor nem prende o Noa.
 */
function keepsPaths(cell, free) {
  const around = STEPS.map(([dx, dy]) => ({ x: cell.x + dx, y: cell.y + dy })).filter(free);
  if (around.length <= 1) return true;
  const near = ({ x, y }) => Math.abs(x - cell.x) <= PATH_WINDOW && Math.abs(y - cell.y) <= PATH_WINDOW;
  const seen = new Set([keyOf(cell), keyOf(around[0])]);
  const queue = [around[0]];
  while (queue.length) {
    const { x, y } = queue.shift();
    STEPS.forEach(([dx, dy]) => {
      const next = { x: x + dx, y: y + dy };
      if (!seen.has(keyOf(next)) && near(next) && free(next)) {
        seen.add(keyOf(next));
        queue.push(next);
      }
    });
  }
  return around.every((tile) => seen.has(keyOf(tile)));
}

/** Tamanho de uma imagem do atlas em blocos. */
export function sizeOf(art) {
  const [, , w, h] = ATLAS_FRAMES[art];
  return { w, h, cols: Math.ceil(w / TILE_SIZE), rows: Math.ceil(h / TILE_SIZE) };
}

/**
 * Blocos ocupados por um objeto colocado com (x, y) no canto superior esquerdo.
 * solid: 'base' (só a última linha: árvores, pessoas), 'all' (cama), 'none' (tapete, flor: no chão)
 * ou 'pass' (portal: não bloqueia; como as árvores, quem anda atrás dele fica escondido).
 */
export function footprintOf({ art, x, y, solid = 'base' }) {
  if (solid === 'none' || solid === 'pass') return [];
  const { cols, rows } = sizeOf(art);
  const cells = [];
  for (let row = solid === 'all' ? 0 : rows - 1; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) cells.push({ x: x + col, y: y + row });
  }
  return cells;
}

/** Blocos de uma cerca retangular, sem as aberturas (porteiras). */
export function fenceCells({ x, y, w, h, gaps = [] }) {
  const cells = [];
  for (let col = x; col < x + w; col += 1) cells.push({ x: col, y }, { x: col, y: y + h - 1 });
  for (let row = y + 1; row < y + h - 1; row += 1) cells.push({ x, y: row }, { x: x + w - 1, y: row });
  return cells.filter((cell) => !gaps.some(([gx, gy]) => gx === cell.x && gy === cell.y));
}

/** Blocos de uma casa vista de fora (telhado + parede), menos a porta. */
export function buildingCells({ x, y, w, h, door }) {
  const cells = [];
  for (let row = y; row < y + h; row += 1) {
    for (let col = x; col < x + w; col += 1) {
      if (!(row === y + h - 1 && col === x + door)) cells.push({ x: col, y: row });
    }
  }
  return cells;
}

/**
 * @param {Object} map
 * @param {(spotId: string) => boolean} isRemoved  lugares que sumiram do mapa
 */
export function createMapModel(map, isRemoved) {
  const cols = map.ground[0].length;
  const rows = map.ground.length;
  const withCells = (spot) => ({
    ...spot,
    // Itens de missão com figura (sem imagem do atlas) ocupam só o próprio bloco.
    cells: spot.cells ?? (spot.art ? footprintOf({ ...spot, solid: spot.solid ?? 'base' }) : [{ x: spot.x, y: spot.y }]),
  });
  const spots = map.spots.map(withCells);

  const blocked = new Set([
    ...(map.objects ?? []).flatMap(footprintOf),
    ...(map.buildings ?? []).flatMap(buildingCells),
    ...(map.fences ?? []).flatMap(fenceCells),
  ].map(keyOf));

  // Entradas das cercas: os itens de missão ficam, de preferência, do lado de dentro.
  const fenceGaps = new Set((map.fences ?? []).flatMap((fence) => (fence.gaps ?? []).map(([x, y]) => keyOf({ x, y }))));

  const inside = ({ x, y }) => x >= 0 && y >= 0 && x < cols && y < rows;
  const legendAt = ({ x, y }) => map.legend[map.ground[y][x]];
  const spotAt = (tile) => spots.find((spot) => !isRemoved(spot.id) && spot.cells.some((cell) => sameTile(cell, tile))) ?? null;
  const doorAt = (tile) => map.doors.find((door) => sameTile(door, tile)) ?? null;

  const isWalkable = (tile) => {
    if (!inside(tile) || legendAt(tile).solid || blocked.has(keyOf(tile))) return false;
    return !spotAt(tile);
  };

  return {
    cols,
    rows,
    spots,
    inside,
    legendAt,
    spotAt,
    doorAt,
    isWalkable,
    /** Lugar temporário (item de missão, pista); devolve o lugar com `cells`. */
    addSpot(spot) {
      const added = withCells(spot);
      spots.push(added);
      return added;
    },
    removeSpot(id) {
      const index = spots.findIndex((spot) => spot.id === id);
      if (index >= 0) spots.splice(index, 1);
    },
    /**
     * Blocos livres perto de um lugar, do mais perto para o mais longe, para espalhar
     * itens de missão: sem encostar em outros objetos, longe uns dos outros e de onde
     * o Noa está, e nunca num bloco que fecharia uma passagem (keepsPaths).
     * Tentativas, da melhor para a mais simples (PLACEMENT_TRIES): do mesmo lado da
     * cerca que o lugar, fora de corredores e bem espalhados; depois mais perto; por
     * último, passando pelas entradas das cercas.
     * @param {{ x: number, y: number }} origin
     * @param {number} count
     * @param {{ avoid?: Array<{ x: number, y: number }> }} [options]  blocos a deixar livres (onde o Noa está)
     */
    freeCellsNear(origin, count, { avoid = [] } = {}) {
      const found = [];
      const apart = (a, b, gap) => Math.max(Math.abs(a.x - b.x), Math.abs(a.y - b.y)) >= gap;
      const roomy = ({ x, y }) => STEPS.every(([dx, dy]) => !spotAt({ x: x + dx, y: y + dy }));
      const free = (tile) => isWalkable(tile) && !found.some((cell) => sameTile(cell, tile));
      // Corredor: parede dos dois lados (a até 2 blocos), na horizontal ou na vertical.
      const wall = (x, y) => !isWalkable({ x, y });
      const side = (x, y, dx, dy) => wall(x + dx, y + dy) || wall(x + 2 * dx, y + 2 * dy);
      const open = ({ x, y }) => !(side(x, y, -1, 0) && side(x, y, 1, 0)) && !(side(x, y, 0, -1) && side(x, y, 0, 1));
      const home = spotAt(origin);
      PLACEMENT_TRIES.forEach(({ gap, openOnly, crossGaps }) => {
        const seen = new Set([keyOf(origin)]);
        const queue = [{ ...origin, distance: 0 }];
        while (queue.length && found.length < count) {
          const current = queue.shift();
          if (current.distance >= 2 && free(current) && roomy(current) && (!openOnly || open(current))
            && keepsPaths(current, free) && avoid.every((tile) => apart(tile, current, 2))
            && found.every((cell) => apart(cell, current, gap))) {
            found.push({ x: current.x, y: current.y });
          }
          STEPS.forEach(([dx, dy]) => {
            const next = { x: current.x + dx, y: current.y + dy, distance: current.distance + 1 };
            if (seen.has(keyOf(next)) || !inside(next) || (!crossGaps && fenceGaps.has(keyOf(next)))) return;
            if (isWalkable(next) || (home && spotAt(next) === home)) { // sai de dentro do próprio lugar, nunca pela cerca
              seen.add(keyOf(next));
              queue.push(next);
            }
          });
        }
      });
      return found;
    },
    /** Distância (em pixels) de um ponto até o bloco mais próximo do lugar. */
    distanceToSpot(spot, point) {
      return Math.min(...spot.cells.map(({ x, y }) => {
        const dx = Math.max(x * TILE_SIZE - point.x, 0, point.x - (x + 1) * TILE_SIZE);
        const dy = Math.max(y * TILE_SIZE - point.y, 0, point.y - (y + 1) * TILE_SIZE);
        return Math.hypot(dx, dy);
      }));
    },
    /** O lugar mais perto de um ponto, até `reach` pixels (lugares que sumiram não contam). */
    nearestSpot(point, reach) {
      let best = null;
      let bestDistance = Infinity;
      spots.forEach((spot) => {
        const distance = isRemoved(spot.id) ? Infinity : this.distanceToSpot(spot, point);
        if (distance <= reach && distance < bestDistance) { best = spot; bestDistance = distance; }
      });
      return best;
    },
  };
}
