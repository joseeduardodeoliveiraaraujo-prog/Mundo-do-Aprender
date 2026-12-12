/**
 * Dados do módulo "Minha Rotina" (somente dados, sem lógica).
 *
 * Catálogo (cartões e objetos): routine/catalog.js.
 * Atividades e descrição de cada tipo: routine/activities.js.
 * Os textos das missões ficam em js/data/world/world.js (texts.quest).
 */

import { cards, objects } from './routine/catalog.js';
import { activities } from './routine/activities.js';

export const routineData = Object.freeze({
  moduleId: 'routine',
  version: 5,
  cards,
  objects,
  activities,
});
