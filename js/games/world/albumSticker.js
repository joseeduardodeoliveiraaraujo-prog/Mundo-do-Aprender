/**
 * Uma figurinha do "Álbum de figurinhas" (stickerAlbum.js), com o número fixo do espaço.
 *
 * Ganha: "colada", com borda branca, a cor do lugar ao fundo e "✓ Colada" escrito.
 * Vazia: borda tracejada, número grande, silhueta clara e o que fazer para ganhar.
 * A diferença nunca depende só da cor: o texto embaixo sempre diz o estado.
 */

import { el } from '../../components/dom.js';
import { createIcon } from '../../components/icons.js';
import { fillTemplate } from '../../components/text.js';
import { createAtlasArt } from './atlasArt.js';

/**
 * @param {{ spot: Object, earned: boolean, number: number }} sticker
 * @param {Object} texts  worldData.texts.album
 * @returns {HTMLLIElement}
 */
export function createAlbumSticker({ spot, earned, number }, texts) {
  const hint = spot.animal ? texts.hintAnimal : texts.hintChallenge;
  const label = earned
    ? fillTemplate(texts.earnedLabel, { number, label: spot.label })
    : fillTemplate(texts.emptyLabel, { number, label: spot.label, hint });
  const status = earned
    ? el('span', { className: 'album__status album__status--earned' }, [createIcon('check'), el('span', { text: texts.earned })])
    : el('span', { className: 'album__status' }, [createIcon(spot.animal ? 'search' : 'star'), el('span', { text: hint })]);

  return el('li', {
    className: `album__sticker${earned ? '' : ' album__sticker--empty'}`,
    attrs: { 'aria-label': label },
  }, [
    el('span', { className: 'album__art', attrs: { 'aria-hidden': 'true' } }, [
      el('span', { className: 'album__number', text: String(number).padStart(2, '0') }),
      createAtlasArt(spot.art, 64),
    ]),
    el('span', { className: 'album__name', attrs: { 'aria-hidden': 'true' }, text: spot.label }),
    el('span', { attrs: { 'aria-hidden': 'true' } }, [status]),
  ]);
}
