/**
 * Dados do módulo "Eu Me Comunico" (somente dados, sem lógica).
 *
 * Catálogo (pessoas e cartões): communication/catalog.js.
 * Atividades e descrição de cada tipo: communication/activities.js.
 * Os textos das missões ficam em js/data/world/world.js (texts.quest).
 */

import { people, cards } from './communication/catalog.js';
import { activities } from './communication/activities.js';

export const communicationData = Object.freeze({
  moduleId: 'communication',
  version: 3,
  people,
  cards,
  activities,
});
