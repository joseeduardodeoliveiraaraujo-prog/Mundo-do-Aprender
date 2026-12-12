/**
 * "Álbum de figurinhas": as pessoas, as coisas do dia e os animais do Bairro do Noa.
 * Cada desafio feito e cada animal encontrado vira uma figurinha (regras em albumState.js).
 *
 * Um livro aberto: uma aba por página (Amigos, Coisas do dia, Animais) e duas folhas com as
 * figurinhas separadas por lugar (Em casa, Na fazendinha…). Em tela estreita, as folhas ficam
 * uma embaixo da outra. A página só muda quando a criança toca numa aba.
 *
 * Recompensa calma, sem competição: não há prazo nem ranking. As figurinhas que faltam
 * aparecem apagadas, com o número, o nome e o que fazer para ganhar (nada fica escondido).
 * Mostrado numa janela do menu do jogo (gamePanel.js); atualiza com refresh().
 */

import { el } from '../../components/dom.js';
import { fillTemplate } from '../../components/text.js';
import { albumPages } from './albumState.js';
import { createAlbumSticker } from './albumSticker.js';

const BOOK_ID = 'album-book';

/** Quantas figurinhas da lista já foram ganhas. */
const countEarned = (stickers) => ({ completed: stickers.filter((s) => s.earned).length, total: stickers.length });

/**
 * @param {{ data: Object, texts: Object }} options  data = worldData; texts = worldData.texts.album
 * @returns {{ element: HTMLElement, refresh: () => { completed: number, total: number, summary: string } }}
 */
export function createStickerAlbum({ data, texts }) {
  const summary = el('p', { className: 'album__summary' });
  const tabs = el('div', { className: 'album__tabs', attrs: { role: 'group', 'aria-label': texts.pagesLabel } });
  const book = el('div', { className: 'album__book', attrs: { id: BOOK_ID } });
  const element = el('div', { className: 'album' }, [
    summary,
    el('p', { className: 'album__intro', text: texts.intro }),
    el('div', { className: 'album__spread' }, [tabs, book]),
  ]);
  let current = 0;
  let pages = [];

  function group({ title, place, stickers }) {
    return el('section', { className: `album__group album__group--${place}` }, [
      el('h3', { className: 'album__group-title' }, [
        el('span', { text: title }),
        el('span', { className: 'album__group-count', text: fillTemplate(texts.group, countEarned(stickers)) }),
      ]),
      el('ol', { className: 'album__list' }, stickers.map((sticker) => createAlbumSticker(sticker, texts))),
    ]);
  }

  /** Folha da esquerda: a primeira metade dos grupos; da direita: o resto. */
  function renderBook() {
    const { groups } = pages[current];
    const half = Math.ceil(groups.length / 2);
    book.replaceChildren(...[groups.slice(0, half), groups.slice(half)]
      .filter((leaf) => leaf.length)
      .map((leaf) => el('div', { className: 'album__leaf' }, leaf.map(group))));
  }

  function renderTabs() {
    tabs.replaceChildren(...pages.map((page, index) => {
      const count = countEarned(page.stickers);
      const tab = el('button', {
        className: 'album__tab',
        attrs: {
          type: 'button',
          'aria-pressed': String(index === current),
          'aria-controls': BOOK_ID,
          'aria-label': fillTemplate(texts.page, { title: page.title, ...count }),
        },
      }, [
        el('span', { className: 'album__tab-title', text: page.title }),
        el('span', { className: 'album__tab-count', text: fillTemplate(texts.tabCount, count) }),
      ]);
      tab.addEventListener('click', () => {
        current = index;
        renderTabs();
        renderBook();
        tabs.children[index].focus();
      });
      return tab;
    }));
  }

  function refresh() {
    pages = albumPages(data);
    current = Math.min(current, pages.length - 1);
    renderTabs();
    renderBook();
    const { completed, total } = countEarned(pages.flatMap((page) => page.stickers));
    summary.textContent = fillTemplate(texts.summary, { completed, total });
    return { completed, total, summary: summary.textContent };
  }

  refresh();
  return { element, refresh };
}
