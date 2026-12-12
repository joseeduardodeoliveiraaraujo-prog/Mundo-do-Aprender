/**
 * Escolha da atividade de um lugar com desafio (`challenge: { module, part }`).
 *
 * nextActivity: a primeira atividade ainda não feita da parte; quando todas já
 * foram feitas, uma de cada vez, em ordem, para repetir. A atividade vira missão
 * no mapa (quest/adapters/) ou cena de perto (closeup/).
 */

import { MODULES } from '../../modules.js';
import { getCompletedActivityIds } from '../../progress.js';

/** Última atividade aberta em cada parte já completa (para repetir em ordem). */
const replayIndex = new Map();

/** Atividades de uma parte e quantas já foram feitas. */
export function challengeProgress({ module: moduleId, part }) {
  const module = MODULES.find(({ id }) => id === moduleId);
  const activities = module.data.activities.filter((activity) => activity.part === part);
  const done = new Set(getCompletedActivityIds(moduleId));
  return { module, activities, completed: activities.filter(({ id }) => done.has(id)).length, total: activities.length };
}

/** @returns {{ module, activity, isReplay: boolean }} */
export function nextActivity(challenge) {
  const { module, activities } = challengeProgress(challenge);
  return { module, ...pickActivity(challenge, activities) };
}

function pickActivity(challenge, activities) {
  const done = new Set(getCompletedActivityIds(challenge.module));
  const pending = activities.findIndex(({ id }) => !done.has(id));
  if (pending >= 0) return { activity: activities[pending], isReplay: false };
  const key = `${challenge.module}:${challenge.part}`;
  const next = ((replayIndex.get(key) ?? -1) + 1) % activities.length;
  replayIndex.set(key, next);
  return { activity: activities[next], isReplay: true };
}
