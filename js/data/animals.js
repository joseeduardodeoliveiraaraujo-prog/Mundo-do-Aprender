/**
 * Dados do módulo "Explorando os Animais" (somente dados, sem lógica).
 *
 * Catálogo (animais, habitats, regiões): animals/catalog.js.
 * Atividades e descrição de cada tipo: animals/activities.js.
 * Os textos das missões ficam em js/data/world/world.js (texts.quest).
 */

import { animals, habitats, regions } from './animals/catalog.js';
import { activities } from './animals/activities.js';

export const animalsData = Object.freeze({
  moduleId: 'animals',
  version: 4,
  animals,
  habitats,
  regions,
  activities,
});
