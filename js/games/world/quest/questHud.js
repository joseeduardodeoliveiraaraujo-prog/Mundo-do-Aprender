/**
 * Painel de objetivo das missões de procurar e de pegar e levar: fica na coluna ao lado
 * do mapa (no celular, embaixo dele), sozinho durante a missão, para o mapa ficar
 * inteiro à vista enquanto Noa anda (world.js, world.css). Tem três partes, sempre na mesma ordem:
 *   1. o objetivo, um contador curto e "Parar o desafio";
 *   2. um cartão por item (desenho, nome e estado). O cartão é o próprio botão:
 *      cada item aparece uma vez só. Nas pistas, a foto da história vem antes dos
 *      cartões, com uma tampa numerada por pista que ainda falta;
 *   3. a faixa "Agora", com uma instrução e, se for o caso, um botão.
 * Durante as falas e perguntas da missão, o painel continua na coluna, só com o objetivo
 * e a faixa "Agora" (questRunner.js), para a coluna nunca ficar vazia.
 * As cenas de perto usam o mesmo painel com a lista do que foi feito, o que acabou
 * de acontecer e botões de ação (`items`, `note`, `actions`).
 */

import { el } from '../../../components/dom.js';
import { createButton } from '../../../components/button.js';
import { createIcon } from '../../../components/icons.js';
import { createAtlasArt } from '../atlasArt.js';

const CARD_ART = 40; // lado do desenho do cartão, em px
const STATE_ICONS = { todo: 'hand', holding: 'arrowRight', done: 'check' };
const COVER_ART = 16; // lupa da tampa (peça de 16 px do atlas, 1×)

/** Tampa sobre uma parte da foto: número e lupa. `opening`: acabou de sair (some devagar, uma vez). */
function createCover({ area, label, opening }) {
  const cover = el('span', { className: `quest-hud__cover${opening ? ' is-opening' : ''}` }, [
    el('span', { className: 'quest-hud__cover-number', text: label }),
    createAtlasArt('clue', COVER_ART),
  ]);
  Object.assign(cover.style, { left: `${area.x}%`, top: `${area.y}%`, width: `${area.w}%`, height: `${area.h}%` });
  return cover;
}

/** Um cartão de item. Só o que ainda pode ser escolhido (`onClick`) é botão. */
function createCard({ label, image, art, state = 'todo', status, action, onClick }) {
  const children = [
    image ? el('img', { className: 'quest-card__image', attrs: { src: image, alt: '', width: CARD_ART, height: CARD_ART } })
      : art && createAtlasArt(art, CARD_ART),
    el('span', { className: 'quest-card__text' }, [
      el('span', { className: 'quest-card__name', text: label }),
      el('span', { className: 'quest-card__status' }, [createIcon(STATE_ICONS[state]), el('span', { text: status })]),
    ]),
  ];
  const className = `quest-card quest-card--${state}`;
  if (!onClick) return el('li', {}, [el('div', { className }, children)]);
  const button = el('button', { className, attrs: { type: 'button', 'aria-label': action } }, children);
  button.addEventListener('click', onClick);
  return el('li', {}, [button]);
}

/**
 * @param {{ texts: { stop: string, goal: string, checklist: string, now: string }, onStop: () => void }} options
 */
export function createQuestHud({ texts, onStop }) {
  const goal = el('p', { className: 'quest-hud__goal' });
  const photoImage = el('img', { className: 'quest-hud__photo-image', attrs: { alt: '' } });
  const covers = el('span', { className: 'quest-hud__covers', attrs: { 'aria-hidden': 'true' } });
  const photo = el('figure', { className: 'quest-hud__photo', attrs: { hidden: true } }, [photoImage, covers]);
  const counter = el('p', { className: 'quest-hud__counter', attrs: { hidden: true } });
  const cards = el('ul', { className: 'quest-hud__cards', attrs: { role: 'list', hidden: true } });
  const list = el('ul', { className: 'quest-hud__list', attrs: { role: 'list', 'aria-label': texts.checklist } });
  const note = el('p', { className: 'quest-hud__note', attrs: { hidden: true } });
  const buttons = el('div', { className: 'quest-hud__buttons', attrs: { role: 'group' } });
  const nowText = el('p', { className: 'quest-hud__now-text' });
  const now = el('div', { className: 'quest-hud__now', attrs: { hidden: true } }, [
    el('span', { className: 'quest-hud__now-tag', text: texts.now }),
    nowText,
  ]);
  const stop = createButton({ label: texts.stop, variant: 'ghost', icon: 'pause', className: 'quest-hud__stop', onClick: onStop });
  const element = el('section', { className: 'quest-hud', attrs: { hidden: true, 'aria-label': texts.goal, 'aria-live': 'polite' } }, [
    el('div', { className: 'quest-hud__top' }, [createIcon('flag'), goal, counter, stop]),
    photo, cards, list, note, buttons, now,
  ]);

  return {
    element,
    /**
     * @param {Object} state
     * @param {string} state.goal
     * @param {string} [state.counter]  ex.: "Levados: 1 de 4"
     * @param {Array<{ label: string, image?: string, art?: string, state?: 'todo'|'holding'|'done', status: string,
     *   action?: string, onClick?: () => void }>} [state.cards]  `action`: nome do botão para leitores de tela
     * @param {{ text: string, action?: { label: string, onClick: () => void } }} [state.now]
     * @param {{ src: string, alt: string, covers: Array<{ area: { x: number, y: number, w: number, h: number },
     *   label: string, open: boolean, opening?: boolean }> }} [state.photo]  pistas: a foto e as tampas
     * @param {Array<{ label: string, done: boolean }>} [state.items]  cenas de perto: lista do que foi feito
     * @param {string} [state.note]  cenas de perto: o que acabou de acontecer
     * @param {Array<{ label: string, onClick: () => void }>} [state.actions]  cenas de perto: botões
     * @param {boolean} [state.talking]  a caixa de conversa está aberta e já tem "Parar o desafio"
     */
    show({ goal: text, counter: count, photo: photoState, cards: cardList = [], now: nowState, items = [], note: noteText, actions = [], talking = false }) {
      // O teclado continua no mesmo cartão (ou no botão da faixa) depois de redesenhar.
      const focused = element.contains(document.activeElement) && !document.activeElement.closest('.quest-hud__stop');
      element.hidden = false;
      stop.hidden = talking;
      goal.textContent = text;
      counter.hidden = !count;
      counter.textContent = count ?? '';
      photo.hidden = !photoState;
      element.classList.toggle('quest-hud--photo', Boolean(photoState));
      if (photoState) {
        if (photoImage.getAttribute('src') !== photoState.src) photoImage.src = photoState.src;
        photoImage.alt = photoState.alt;
        covers.replaceChildren(...photoState.covers.filter((cover) => !cover.open || cover.opening).map(createCover));
      }
      cards.hidden = cardList.length === 0;
      cards.replaceChildren(...cardList.map(createCard));
      list.hidden = items.length === 0;
      list.replaceChildren(...items.map((item) => el('li', { className: `quest-hud__item${item.done ? ' is-done' : ''}` }, [
        el('span', { className: 'quest-hud__mark', attrs: { 'aria-hidden': 'true' } }, item.done ? [createIcon('check')] : []),
        el('span', { text: item.label }),
      ])));
      note.hidden = !noteText;
      note.textContent = noteText ?? '';
      buttons.hidden = actions.length === 0;
      buttons.replaceChildren(...actions.map((action) => createButton({
        label: action.label, variant: 'secondary', className: 'quest-hud__button', onClick: action.onClick,
      })));
      now.hidden = !nowState;
      nowText.textContent = nowState?.text ?? '';
      now.querySelector('.quest-hud__now-button')?.remove();
      if (nowState?.action) {
        now.append(createButton({
          label: nowState.action.label, variant: 'primary', icon: 'arrowRight', iconPosition: 'end',
          className: 'quest-hud__now-button', onClick: nowState.action.onClick,
        }));
      }
      if (focused) (now.querySelector('button') ?? cards.querySelector('button'))?.focus({ preventScroll: true });
    },
    hide() {
      element.hidden = true;
    },
  };
}
