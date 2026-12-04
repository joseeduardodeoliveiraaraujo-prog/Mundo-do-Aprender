/**
 * Botão grande do menu do jogo (desenho do mapa + nome + contador) que abre uma janela
 * (<dialog>) com o conteúdo: Agenda do dia, Álbum de figurinhas, Ir até um lugar.
 *
 * A janela tem "Voltar ao jogo" sempre no topo; Esc também fecha, e o foco volta ao botão.
 * Só abre com o toque da criança.
 */

import { el } from '../../components/dom.js';
import { createButton } from '../../components/button.js';
import { createAtlasArt } from './atlasArt.js';

/**
 * @param {{ id: string, label: string, title: string, art: string, closeLabel: string,
 *   content: HTMLElement, className?: string }} options
 *   label: nome curto no botão; title: título da janela; art: imagem do atlas
 * @returns {{ tile: HTMLButtonElement, dialog: HTMLDialogElement,
 *   setBadge: (text: string, summary: string) => void, close: () => void }}
 */
export function createGamePanel({ id, label, title, art, closeLabel, content, className = '' }) {
  const titleId = `game-panel-${id}`;
  const dialog = el('dialog', { className: `app-dialog game-panel ${className}`.trim(), attrs: { 'aria-labelledby': titleId } }, [
    el('div', { className: 'game-panel__content' }, [
      el('div', { className: 'game-panel__header' }, [
        el('h2', { className: 'app-dialog__title game-panel__title', attrs: { id: titleId }, text: title }),
        createButton({ label: closeLabel, variant: 'primary', icon: 'arrowLeft', onClick: () => dialog.close() }),
      ]),
      content,
    ]),
  ]);

  const badge = el('span', { className: 'game-tile__badge', attrs: { 'aria-hidden': 'true', hidden: true } });
  const tile = el('button', { className: 'game-tile', attrs: { type: 'button', 'aria-label': title } }, [
    createAtlasArt(art, 48),
    el('span', { className: 'game-tile__label', text: label }),
    badge,
  ]);
  tile.addEventListener('click', () => { if (!dialog.open) dialog.showModal(); });
  dialog.addEventListener('close', () => tile.focus({ preventScroll: true }));

  return {
    tile,
    dialog,
    /** Contador no botão (ex.: "2/21") e o texto completo para leitores de tela. */
    setBadge(text, summary) {
      badge.textContent = text;
      badge.hidden = !text;
      tile.setAttribute('aria-label', summary ? `${title}. ${summary}` : title);
    },
    close() { if (dialog.open) dialog.close(); },
  };
}
