/**
 * Monta a missão de um caminho fechado (lugar com `gate`): Noa explica o que aconteceu, a cena de
 * perto do quebra-cabeça abre e, no fim, o caminho fica aberto. Não é atividade de módulo:
 * não registra progresso nem estrela (a missão não tem `activity`).
 */

import { gatePuzzles } from '../../data/world/gates.js';
import { NOA } from './quest/adapters/common.js';
import { openGate } from './gates.js';
import { playEffect } from '../../soundEffects.js';

/** O passo do quebra-cabeça: cena de perto ou achar um objeto no mapa e levar até o caminho. */
function puzzleStep(puzzle, spot, world) {
  if (puzzle.kind === 'carry') {
    return {
      kind: 'carry', speaker: NOA, goal: puzzle.goal, to: spot.id, emptyHint: puzzle.emptyHint,
      near: world.spotById(puzzle.near)?.cells[0] ?? spot.cells[0],
      items: puzzle.items, required: puzzle.items.filter((item) => item.ok).map((item) => item.id),
    };
  }
  return {
    kind: 'closeup', speaker: NOA, def: puzzle.closeup, goal: puzzle.goal, checklist: 'done',
    tasks: puzzle.tasks, actions: puzzle.actions, choose: puzzle.choose,
  };
}

/**
 * @param {Object} spot   lugar com `gate`
 * @param {Object} world  createWorldScene(...)
 * @returns {Object|null} missão para o questRunner (null se o quebra-cabeça não existir)
 */
export function buildGateQuest(spot, world) {
  const puzzle = gatePuzzles[spot.gate];
  if (!puzzle) {
    console.warn(`Caminho "${spot.gate}" sem quebra-cabeça em gatePuzzles.`);
    return null;
  }
  return {
    speaker: NOA,
    success: puzzle.success,
    steps: [{ kind: 'say', speaker: NOA, text: puzzle.intro }, puzzleStep(puzzle, spot, world)],
    onComplete: () => {
      playEffect('unlock');
      openGate(spot.gate);
      world.openGate(spot.id);
    },
  };
}
