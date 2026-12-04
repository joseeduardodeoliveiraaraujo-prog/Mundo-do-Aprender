/**
 * "Agenda do dia": o dia do Noa em partes (manhã em casa, escola, bairro…), com o desenho de
 * cada lugar, o que já foi feito e o que vem agora. Dá previsibilidade: a criança vê o dia
 * inteiro antes de começar e sabe quanto falta. Só mostra; quem leva até lá é o "Próximo passo".
 *
 * Fica fechada (um <details>) até a criança abrir. Atualiza depois de cada desafio (refresh).
 * Com "Caminhos sempre abertos", os caminhos fechados saem da agenda (não são tarefa).
 */

import { el } from '../../components/dom.js';
import { createIcon } from '../../components/icons.js';
import { fillTemplate } from '../../components/text.js';
import { getSettings } from '../../settings.js';
import { ATLAS_FRAMES, ATLAS_SRC } from '../../data/world/atlas.js';
import { findSpot, findNextStep, isPending } from './nextStep.js';

const ART_BOX = 64; // px; o desenho cresce em números inteiros (pixel art nítida)
const ATLAS_SIZE = [512, 318]; // tamanho de assets/images/world/atlas.png

/** Desenho do lugar, recortado do atlas do mapa (decorativo: o nome vem ao lado). */
function createArt(name) {
  const box = el('span', { className: 'agenda__art', attrs: { 'aria-hidden': 'true' } });
  const frame = ATLAS_FRAMES[name];
  if (!frame) return box;
  const [x, y, width, height] = frame;
  const scale = Math.max(1, Math.floor(ART_BOX / Math.max(width, height)));
  const image = el('span', { className: 'agenda__art-image' });
  Object.assign(image.style, {
    width: `${width * scale}px`,
    height: `${height * scale}px`,
    backgroundImage: `url("${ATLAS_SRC}")`,
    backgroundSize: `${ATLAS_SIZE[0] * scale}px ${ATLAS_SIZE[1] * scale}px`,
    backgroundPosition: `${-x * scale}px ${-y * scale}px`,
  });
  box.append(image);
  return box;
}

/**
 * @param {{ data: Object, texts: { summary: string, done: string, now: string } }} options
 *   data = worldData; texts = worldData.texts.agenda
 * @returns {{ element: HTMLDetailsElement, refresh: () => void }}
 */
export function createDayAgenda({ data, texts }) {
  const summary = el('summary');
  const body = el('div', { className: 'agenda__periods' });
  const element = el('details', { className: 'world__agenda agenda' }, [summary, body]);

  function item(spot, status) {
    const label = status ? `${spot.label} — ${texts[status]}` : spot.label;
    return el('li', { className: `agenda__item${status ? ` agenda__item--${status}` : ''}`, attrs: { 'aria-label': label } }, [
      createArt(spot.art),
      el('span', { className: 'agenda__label', text: spot.label }),
      status && el('span', { className: 'agenda__status', attrs: { 'aria-hidden': 'true' } }, [
        createIcon(status === 'done' ? 'check' : 'arrowRight'), el('span', { text: texts[status] }),
      ]),
    ]);
  }

  function refresh() {
    const skipGates = getSettings().openPaths;
    const next = findNextStep(data)?.spot;
    let completed = 0;
    let total = 0;
    body.replaceChildren(...data.journey.map((period) => {
      const spots = period.steps.map((id) => findSpot(data, id)?.spot).filter((spot) => spot && !(skipGates && spot.gate));
      const items = spots.map((spot) => {
        const done = !isPending(spot);
        total += 1;
        if (done) completed += 1;
        return item(spot, done ? 'done' : spot === next ? 'now' : null);
      });
      return el('section', { className: 'agenda__period' }, [
        el('h2', { className: 'agenda__title', text: period.title }),
        el('ol', { className: 'agenda__list' }, items),
      ]);
    }));
    summary.textContent = fillTemplate(texts.summary, { completed, total });
  }

  refresh();
  return { element, refresh };
}
