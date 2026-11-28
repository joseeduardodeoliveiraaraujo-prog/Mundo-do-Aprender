/**
 * "Ir até um lugar": botões para cada lugar do mapa atual e para as portas. É a forma de
 * andar sem tocar no mapa (teclado, leitor de tela e quem não consegue tocar no lugar certo).
 * Caminhos já abertos (gates.js) saem da lista: o lugar que bloqueava não existe mais.
 */

import { el } from '../../components/dom.js';
import { createButton } from '../../components/button.js';
import { fillTemplate } from '../../components/text.js';
import { isGateOpen } from './gates.js';

/**
 * @param {{ texts: { places: string, goTo: string }, world: Object }} options  world = createWorldScene(...)
 * @returns {{ element: HTMLElement, show: (map: Object) => void }}
 */
export function createPlacesList({ texts, world }) {
  const list = el('div', { className: 'world__places-list' });
  const element = el('details', { className: 'world__places' }, [el('summary', { text: texts.places }), list]);

  /** Mostra os lugares e as portas de um mapa (chamado ao trocar de mapa e depois de cada desafio). */
  function show(map) {
    list.replaceChildren(
      ...map.spots.filter((spot) => !(spot.gate && isGateOpen(spot.gate))).map((spot) => createButton({
        label: fillTemplate(texts.goTo, spot), variant: 'secondary', className: 'world__place-button', onClick: () => world.goToSpot(spot.id),
      })),
      ...map.doors.map((door, index) => createButton({
        label: door.label, variant: 'secondary', className: 'world__place-button', icon: 'arrowRight', iconPosition: 'end', onClick: () => world.goToDoor(index),
      })),
    );
  }

  return { element, show };
}
