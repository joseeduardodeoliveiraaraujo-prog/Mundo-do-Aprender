/**
 * soundPlayer.js — painel de som opcional de uma atividade.
 *
 * - Com gravação: "Ouvir o som" (vira "Ouvir de novo" depois da primeira vez; nunca toca
 *   sozinho) e "Ver o som escrito", que mostra/esconde a forma escrita (ex.: "Muuu!"),
 *   para que a atividade possa ser feita totalmente sem áudio.
 * - Sem gravação: só a forma escrita, já à vista (o jogo não usa voz sintética).
 * - Uma mensagem curta explica quando o som está desligado ou quando não pôde tocar.
 */

import { el } from './dom.js';
import { createButton } from './button.js';
import { playSound } from '../audio.js';

let playerCount = 0;

const STATUS_TEXT = Object.freeze({
  file: '',
  muted: 'Os sons estão desligados. Você pode ligá-los em Configurações ou ver o som escrito.',
  unavailable: 'Não foi possível tocar o som neste aparelho. Você pode ver o som escrito.',
});

/**
 * @param {Object} options
 * @param {{ file: string|null, text: string }} options.sound
 * @returns {HTMLElement}
 */
export function createSoundPlayer({ sound }) {
  const written = el('p', { className: 'sound-player__written', text: sound.text, attrs: { id: `som-escrito-${++playerCount}` } });
  if (!sound.file) return el('div', { className: 'sound-player' }, [written]);

  const status = el('p', { className: 'sound-player__status', attrs: { 'aria-live': 'polite' } });
  written.hidden = true;

  const play = createButton({
    label: 'Ouvir o som',
    variant: 'module',
    size: 'lg',
    icon: 'speaker',
    className: 'sound-player__play',
    onClick: async () => {
      const result = await playSound(sound);
      play.querySelector('.button__label').textContent = 'Ouvir de novo';
      status.textContent = STATUS_TEXT[result];
    },
  });

  const reveal = createButton({
    label: 'Ver o som escrito',
    variant: 'secondary',
    className: 'sound-player__reveal',
    attrs: { 'aria-expanded': 'false', 'aria-controls': written.id },
    onClick: () => {
      written.hidden = !written.hidden;
      reveal.setAttribute('aria-expanded', String(!written.hidden));
      reveal.querySelector('.button__label').textContent = written.hidden ? 'Ver o som escrito' : 'Esconder o som escrito';
    },
  });

  return el('div', { className: 'sound-player' }, [play, reveal, written, status]);
}
