/**
 * "Cantinho da calma": uma pausa que a criança abre a qualquer momento (até no meio de um
 * desafio). O jogo para; a janela mostra ideias para se acalmar (dados em
 * js/data/world/calmCorner.js), cada uma em passos curtos com o cartão em pixel art.
 *
 * Nada muda sozinho: os passos só avançam com "Próximo". Sem som e sem tempo. Na respiração,
 * um círculo cresce ao puxar o ar e diminui ao soltar, uma vez a cada toque (parado com
 * "Reduzir animações"). "Voltar ao jogo" fica sempre no topo; Esc também fecha.
 */

import { el } from '../../components/dom.js';
import { createButton } from '../../components/button.js';
import { fillTemplate } from '../../components/text.js';
import { cardImage } from '../../data/cards.js';

/** Cartão em pixel art (cena de 48×40): 2× nos botões das ideias, 3× no passo (`big`). */
const card = (name, big = false) => el('img', {
  className: big ? 'calm__card calm__card--big' : 'calm__card',
  attrs: { src: cardImage(name), alt: '', width: big ? 144 : 96, height: big ? 120 : 80 },
});

/**
 * @param {{ texts: Object, onOpen: () => void, onClose: () => void }} options  texts = calmCornerData
 * @returns {{ button: HTMLButtonElement, dialog: HTMLDialogElement, close: () => void }}
 */
export function createCalmCorner({ texts, onOpen, onClose }) {
  const body = el('div', { className: 'calm__body' });
  const dialog = el('dialog', { className: 'app-dialog calm', attrs: { 'aria-labelledby': 'calm-title' } }, [
    el('div', { className: 'calm__content' }, [
      el('div', { className: 'calm__header' }, [
        el('h2', { className: 'app-dialog__title', attrs: { id: 'calm-title' }, text: texts.title }),
        createButton({ label: texts.back, variant: 'primary', icon: 'arrowLeft', onClick: () => dialog.close() }),
      ]),
      body,
    ]),
  ]);

  /** Mostra uma tela da janela e leva o foco ao texto principal (leitores de tela leem). */
  function show(children, focusTarget) {
    body.replaceChildren(...children);
    focusTarget.focus();
  }

  function showIdeas() {
    const message = el('p', { className: 'calm__text', attrs: { tabindex: '-1' }, text: texts.intro });
    show([
      el('img', { className: 'calm__scene', attrs: { src: texts.image.src, alt: texts.image.alt } }),
      message,
      el('p', { className: 'calm__choose', text: texts.choose }),
      el('div', { className: 'calm__ideas' }, texts.ideas.map((idea) => createButton({
        label: idea.label, variant: 'secondary', className: 'calm__idea', onClick: () => showStep(idea, 0),
      }))),
    ], message);
    // O cartão vai dentro do botão, acima do nome (createButton só aceita ícones).
    body.querySelectorAll('.calm__idea').forEach((button, index) => button.prepend(card(texts.ideas[index].card)));
  }

  function showStep(idea, index) {
    const total = idea.steps.length * (idea.repeat ?? 1);
    const done = index >= total;
    const text = el('p', { className: 'calm__text calm__text--step', attrs: { tabindex: '-1' }, text: done ? texts.done : idea.steps[index % idea.steps.length] });
    const breath = idea.breath && !done && el('div', { className: 'calm__breath', attrs: { 'aria-hidden': 'true' } });
    const actions = done
      ? [createButton({ label: texts.again, variant: 'secondary', onClick: () => showStep(idea, 0) })]
      : [createButton({ label: texts.next, variant: 'module', icon: 'arrowRight', iconPosition: 'end', onClick: () => showStep(idea, index + 1) })];
    actions.push(createButton({ label: texts.otherIdea, variant: 'ghost', onClick: showIdeas }));
    show([
      el('div', { className: 'calm__idea-head' }, [card(idea.card, true), el('h3', { className: 'calm__idea-title', text: idea.label })]),
      breath,
      text,
      !done && el('p', { className: 'calm__progress', text: fillTemplate(texts.stepOf, { n: index + 1, total }) }),
      el('div', { className: 'calm__actions' }, actions),
    ].filter(Boolean), text);
    // Puxar o ar: o círculo cresce; soltar: diminui (uma vez, a partir do tamanho anterior).
    if (breath) {
      const inhale = index % 2 === 0;
      breath.classList.add(inhale ? 'calm__breath--out' : 'calm__breath--in');
      requestAnimationFrame(() => requestAnimationFrame(() => {
        breath.classList.replace(inhale ? 'calm__breath--out' : 'calm__breath--in', inhale ? 'calm__breath--in' : 'calm__breath--out');
      }));
    }
  }

  dialog.addEventListener('close', () => onClose());

  const button = createButton({
    label: texts.button, variant: 'ghost', icon: 'heart', className: 'world__calm',
    onClick: () => {
      if (dialog.open) return;
      onOpen();
      dialog.showModal();
      showIdeas();
    },
  });
  dialog.addEventListener('close', () => button.focus());

  return { button, dialog, close: () => { if (dialog.open) dialog.close(); } };
}
