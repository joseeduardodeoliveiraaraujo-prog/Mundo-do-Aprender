/**
 * Contador "Estrelas: X de Y" do jogo. Quando a criança ganha uma estrela, o contador
 * cresce um pouco e fica dourado uma vez (css/world.css: .world__stars--gained); com
 * "Reduzir animações" só o número muda (css/accessibility.css).
 * O número vem sempre do progresso salvo (stars.js).
 */

import { el } from '../../components/dom.js';
import { fillTemplate } from '../../components/text.js';
import { totalStars } from './stars.js';

const GAINED = 'world__stars--gained';

/**
 * @param {string} template  texto com {completed} e {total}
 * @returns {{ element: HTMLElement, refresh: () => boolean }}  refresh devolve true se ganhou estrela
 */
export function createStarCounter(template) {
  const element = el('p', { className: 'world__stars' });
  let shown = null;
  element.addEventListener('animationend', () => element.classList.remove(GAINED));

  function refresh() {
    const stars = totalStars();
    const gained = shown !== null && stars.completed > shown;
    shown = stars.completed;
    element.textContent = fillTemplate(template, stars);
    if (gained) {
      element.classList.remove(GAINED);
      void element.offsetWidth; // reinicia a animação se duas estrelas vierem seguidas
      element.classList.add(GAINED);
    }
    return gained;
  }

  return { element, refresh };
}
