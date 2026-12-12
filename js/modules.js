/**
 * modules.js — catálogo dos quatro módulos da plataforma.
 *
 * Fonte única de verdade para id, rota antiga, título e dados de cada módulo.
 * Os módulos são conteúdo: as atividades viram missões no Bairro do Noa
 * (js/games/world/quest/adapters/<id>.js) ou cenas de perto.
 */

import { emotionsData } from './data/emotions.js';
import { routineData } from './data/routine.js';
import { animalsData } from './data/animals.js';
import { communicationData } from './data/communication.js';

/**
 * @typedef {Object} ModuleInfo
 * @property {string} id           identificador interno (progresso salvo e tradutores de missão)
 * @property {string} route        rota antiga, ex.: '/emocoes' (leva à tela inicial)
 * @property {string} title
 * @property {{ activities: ReadonlyArray<{ id: string }> }} data
 */

/** @type {ReadonlyArray<Readonly<ModuleInfo>>} */
export const MODULES = Object.freeze(
  [
    {
      id: 'emotions',
      route: '/emocoes',
      title: 'Mundo das Emoções',
      data: emotionsData,
    },
    {
      id: 'routine',
      route: '/rotina',
      title: 'Minha Rotina',
      data: routineData,
    },
    {
      id: 'animals',
      route: '/animais',
      title: 'Explorando os Animais',
      data: animalsData,
    },
    {
      id: 'communication',
      route: '/comunicacao',
      title: 'Eu Me Comunico',
      data: communicationData,
    },
  ].map((module) => Object.freeze(module)),
);
