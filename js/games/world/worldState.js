/**
 * Onde Noa está no mundo (mapa, bloco e direção), salvo para continuar depois.
 * Dados ausentes ou inválidos voltam ao ponto de partida. O lugar salvo guarda também a versão
 * dos mapas (`worldData.version`): quando um mapa é redesenhado, o lugar antigo pode cair dentro
 * de uma casa ou da água, então o Noa volta ao ponto de partida (estrelas e figurinhas continuam).
 */

import { readValue, writeValue, removeValue, STORAGE_KEYS } from '../../storage.js';

const FACINGS = Object.freeze(['up', 'down', 'left', 'right']);

/** @returns {{ map: string, x: number, y: number, facing: string }} */
export function loadWorldState(worldData) {
  const saved = readValue(STORAGE_KEYS.WORLD, null);
  const map = worldData.maps[saved?.map];
  if (!map || saved.layout !== worldData.version || !Number.isInteger(saved.x) || !Number.isInteger(saved.y)) return { ...worldData.start };
  const row = map.ground[saved.y];
  const legend = row && map.legend[row[saved.x]];
  if (!legend || legend.solid) return { ...worldData.start };
  return { map: saved.map, x: saved.x, y: saved.y, facing: FACINGS.includes(saved.facing) ? saved.facing : 'down' };
}

/** @param {Object} state  @param {number} layout  versão dos mapas (`worldData.version`) */
export function saveWorldState(state, layout) {
  writeValue(STORAGE_KEYS.WORLD, { ...state, layout });
}

/** Há um lugar salvo (o jogo já foi começado)? */
export const hasWorldState = () => readValue(STORAGE_KEYS.WORLD, null) !== null;

/** Volta Noa ao ponto de partida (novo jogo). */
export function resetWorldState() {
  removeValue(STORAGE_KEYS.WORLD);
}
