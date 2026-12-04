/**
 * Botão "Próximo passo": diz o que fazer agora e leva o Noa até lá (para quem fica sem saber
 * "e agora?"). Segue a ordem de worldData.journey (um dia do Noa, em partes): o primeiro lugar
 * com desafio ainda não feito, ou o caminho fechado que vem antes dele.
 *
 * Só age quando a criança toca no botão. Se o lugar fica em outro mapa, o Noa anda até a
 * porta do caminho (todos os mapas se ligam pelo bairro); lá, um novo toque continua.
 */

import { createButton } from '../../components/button.js';
import { fillTemplate } from '../../components/text.js';
import { isGateOpen } from './gates.js';
import { challengeProgress } from './challengePanel.js';

const HUB = 'neighborhood'; // o bairro liga a casa, a casa da Lia e a escola

/** O lugar ainda tem algo para fazer? (caminho fechado ou atividade não feita) */
export function isPending(spot) {
  if (spot.gate) return !isGateOpen(spot.gate);
  if (!spot.challenge) return false;
  const { completed, total } = challengeProgress(spot.challenge);
  return completed < total;
}

/** @returns {{ spot: Object, mapId: string } | null} o lugar com esse id, em qualquer mapa */
export function findSpot(data, id) {
  for (const [mapId, map] of Object.entries(data.maps)) {
    const spot = map.spots.find((item) => item.id === id);
    if (spot) return { spot, mapId };
  }
  return null;
}

/** @returns {{ spot: Object, mapId: string } | null} o próximo lugar da ordem sugerida */
export function findNextStep(data) {
  for (const id of data.journey.flatMap((period) => period.steps)) {
    const found = findSpot(data, id);
    if (found && isPending(found.spot)) return found;
  }
  return null;
}

/** Índice da porta do mapa atual que leva na direção de `targetMap`. */
function doorToward(map, targetMap) {
  const via = map.doors.findIndex((door) => door.to === targetMap);
  return via >= 0 ? via : map.doors.findIndex((door) => door.to === HUB);
}

/**
 * @param {{ data: Object, world: Object, companion: Object, texts: Object, isBusy: () => boolean }} options
 *   texts = worldData.texts.next; isBusy: um desafio ou cena está aberto
 * @returns {HTMLButtonElement}
 */
export function createNextStepButton({ data, world, companion, texts, isBusy }) {
  const lower = (text) => text.charAt(0).toLowerCase() + text.slice(1);

  function guide() {
    if (isBusy()) return;
    const next = findNextStep(data);
    if (!next) { companion.say(texts.allDone, 'happy'); return; }
    const { spot, mapId } = next;
    const here = world.getState().map;
    if (mapId === here) {
      companion.say(fillTemplate(texts.here, spot), 'happy');
      world.goToSpot(spot.id);
      return;
    }
    const map = data.maps[here];
    const door = doorToward(map, mapId);
    if (door < 0) return;
    companion.say(fillTemplate(texts.elsewhere, { label: spot.label, place: data.maps[mapId].name, door: lower(map.doors[door].label) }), 'happy');
    world.goToDoor(door);
  }

  return createButton({ label: texts.button, variant: 'secondary', icon: 'arrowRight', iconPosition: 'end', className: 'world__next', onClick: guide });
}
