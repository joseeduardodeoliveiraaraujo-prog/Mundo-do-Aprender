/**
 * Álbum de figurinhas: quais figurinhas a criança já ganhou.
 *
 * Uma figurinha é um lugar do mapa (worldData.album). Ela é ganha quando:
 * - o lugar tem desafio e pelo menos uma atividade dele foi feita (vem do progresso salvo); ou
 * - o lugar tem um animal e o Noa já encontrou esse animal no mapa (salvo aqui, por animal:
 *   o cachorro da casa e o do bairro contam igual).
 * Nada se perde: "Novo jogo" apaga tudo de uma vez (resetAlbum).
 */

import { readValue, writeValue, removeValue, STORAGE_KEYS } from '../../storage.js';
import { challengeProgress } from './challengePanel.js';
import { findSpot } from './nextStep.js';

/** Animais já encontrados (dados corrompidos viram lista vazia). */
function metAnimals() {
  const saved = readValue(STORAGE_KEYS.ALBUM, {});
  const animals = saved && Array.isArray(saved.animals) ? saved.animals : [];
  return animals.filter((id) => typeof id === 'string');
}

/** O Noa chegou perto de um animal no mapa. @returns {boolean} true se é a primeira vez */
export function meetAnimal(animalId) {
  const animals = metAnimals();
  if (animals.includes(animalId)) return false;
  writeValue(STORAGE_KEYS.ALBUM, { animals: [...animals, animalId] });
  return true;
}

/** Apaga os animais encontrados (novo jogo). */
export function resetAlbum() {
  removeValue(STORAGE_KEYS.ALBUM);
}

/** A figurinha deste lugar já foi ganha? */
export function hasSticker(spot, met = metAnimals()) {
  if (spot.animal && met.includes(spot.animal)) return true;
  return Boolean(spot.challenge) && challengeProgress(spot.challenge).completed > 0;
}

/**
 * @returns {Array<{ title: string, stickers: Array<{ spot: Object, earned: boolean }> }>}
 *   as páginas do álbum, com cada figurinha e se já foi ganha
 */
export function albumPages(data) {
  const met = metAnimals();
  return data.album.map((page) => ({
    title: page.title,
    stickers: page.stickers.map((id) => findSpot(data, id)?.spot).filter(Boolean)
      .map((spot) => ({ spot, earned: hasSticker(spot, met) })),
  }));
}
