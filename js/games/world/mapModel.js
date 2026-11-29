/**
 * Leitura de um mapa do mundo (sem desenhar nada): o que bloqueia, onde ficam
 * as portas e os lugares que Noa usa. Formato dos dados: js/data/world/world.js.
 */

import { ATLAS_FRAMES, TILE_SIZE } from '../../data/world/atlas.js';
import { sameTile } from './grid.js';

const keyOf = ({ x, y }) => `${x},${y}`;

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
     * Blocos livres perto de um lugar, do mais perto para o mais longe, sem
     * encostar em outros objetos (para espalhar itens de missão).
     */
    freeCellsNear(origin, count, minDistance = 2) {
      const found = [];
      const seen = new Set([keyOf(origin)]);
      const queue = [{ ...origin, distance: 0 }];
      const roomy = ({ x, y }) => [[0, 1], [0, -1], [1, 0], [-1, 0]].every(([dx, dy]) => !spotAt({ x: x + dx, y: y + dy }));
      while (queue.length && found.length < count) {
        const current = queue.shift();
        if (current.distance >= minDistance && isWalkable(current) && roomy(current)
          && !found.some((cell) => Math.abs(cell.x - current.x) + Math.abs(cell.y - current.y) < 2)) {
          found.push({ x: current.x, y: current.y });
        }
        [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([dx, dy]) => {
          const next = { x: current.x + dx, y: current.y + dy, distance: current.distance + 1 };
          if (!seen.has(keyOf(next)) && inside(next) && (isWalkable(next) || next.distance <= 1)) {
            seen.add(keyOf(next));
            queue.push(next);
          }
        });
      }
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
