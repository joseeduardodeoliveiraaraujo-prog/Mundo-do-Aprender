/**
 * "Álbum de figurinhas": as pessoas, as coisas do dia e os animais do Bairro do Noa.
 * Cada desafio feito e cada animal encontrado vira uma figurinha (regras em albumState.js).
 *
 * Recompensa calma, sem competição: não há prazo nem ranking. As figurinhas que faltam
 * aparecem apagadas, com o nome e o que fazer para ganhar (nada fica escondido).
 * Mostrado numa janela do menu do jogo (gamePanel.js); atualiza com refresh().
 */

import { el } from '../../components/dom.js';
import { fillTemplate } from '../../components/text.js';
import { createAtlasArt } from './atlasArt.js';
import { albumPages } from './albumState.js';

/**
 * @param {{ data: Object, texts: Object }} options  data = worldData; texts = worldData.texts.album
 * @returns {{ element: HTMLElement, refresh: () => { completed: number, total: number, summary: string } }}
 */
export function createStickerAlbum({ data, texts }) {
  const summary = el('p', { className: 'album__summary' });
  const pagesBox = el('div', { className: 'album__pages' });
  const element = el('div', { className: 'album' }, [
    summary,
    el('p', { className: 'album__intro', text: texts.intro }),
    pagesBox,
  ]);

  function sticker({ spot, earned }) {
    const hint = spot.animal ? texts.hintAnimal : texts.hintChallenge;
    return el('li', {
      className: `album__sticker${earned ? '' : ' album__sticker--empty'}`,
      attrs: { 'aria-label': earned ? spot.label : fillTemplate(texts.emptyLabel, { label: spot.label, hint }) },
    }, [
      createAtlasArt(spot.art, 64),
      el('span', { className: 'album__name', text: spot.label }),
      !earned && el('span', { className: 'album__hint', attrs: { 'aria-hidden': 'true' }, text: hint }),
    ]);
  }

  function refresh() {
    const pages = albumPages(data);
    const all = pages.flatMap((page) => page.stickers);
    pagesBox.replaceChildren(...pages.map((page) => el('section', { className: 'album__page' }, [
      el('h3', { className: 'album__title', text: fillTemplate(texts.page, { title: page.title, completed: page.stickers.filter((s) => s.earned).length, total: page.stickers.length }) }),
      el('ol', { className: 'album__list' }, page.stickers.map(sticker)),
    ])));
    const completed = all.filter((s) => s.earned).length;
    summary.textContent = fillTemplate(texts.summary, { completed, total: all.length });
    return { completed, total: all.length, summary: summary.textContent };
  }

  refresh();
  return { element, refresh };
}
