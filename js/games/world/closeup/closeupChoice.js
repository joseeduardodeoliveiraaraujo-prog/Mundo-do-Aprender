/**
 * Botões "escolher e pôr" de uma cena de perto (alternativa ao arrastar para teclado e para
 * quem não arrasta), sem entregar a resposta: primeiro a criança escolhe a peça
 * ("Pegar: …"), depois o lugar ("Pôr em: …"). Peça no lugar errado volta, como ao arrastar.
 *
 * A cena descreve isso com `choose: { pieces: [ids], targets: [ids] }` (rótulos vêm das peças).
 * Peças já encaixadas e lugares já ocupados somem da lista.
 */

import { fillTemplate } from '../../../components/text.js';

/**
 * @param {Object} run    cena aberta ({ def, tasks, done, choose, holding })
 * @param {{ pick: string, placeOn: string, pickOther: string }} texts  worldData.texts.quest
 * @param {{ pick: (id: string) => void, place: (id: string, label: string) => void, back: () => void }} on
 * @returns {Array<{ label: string, onClick: () => void }>} botões do painel
 */
export function choiceButtons(run, texts, on) {
  const labelOf = (id) => run.def.pieces.find((piece) => piece.id === id)?.label ?? id;
  const doneTasks = run.tasks.filter((task) => run.done.includes(task.id));
  const placed = (id) => doneTasks.some((task) => task.do.drag === id);
  const filled = (id) => doneTasks.some((task) => task.do.to === id);

  if (!run.holding) {
    return run.choose.pieces.filter((id) => !placed(id))
      .map((id) => ({ label: fillTemplate(texts.pick, { label: labelOf(id) }), onClick: () => on.pick(id) }));
  }
  return [
    ...run.choose.targets.filter((id) => !filled(id)).map((id) => {
      const label = fillTemplate(texts.placeOn, { label: labelOf(id) });
      return { label, onClick: () => on.place(id, label) };
    }),
    { label: texts.pickOther, onClick: on.back },
  ];
}

/** Rótulo de uma peça da cena (para a fala "Você pegou…"). */
export const pieceLabel = (run, id) => run.def.pieces.find((piece) => piece.id === id)?.label ?? id;
