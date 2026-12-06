/**
 * Mede quanto da parte de baixo do mapa a caixa de conversa cobre e avisa a cena,
 * para a câmera subir e o Noa continuar à vista (worldCamera.js → setCameraInset).
 *
 * Em telas largas a caixa fica por cima do mapa (css/quest-overlay.css); no celular
 * ela fica embaixo dele e o valor é zero. Mede de novo quando a caixa abre, fecha
 * ou muda de tamanho (outra fala, tamanho do texto, giro do tablet).
 */

/**
 * @param {Object} options
 * @param {HTMLElement} options.stage    palco do mapa
 * @param {HTMLElement} options.dialog   caixa de conversa
 * @param {number} options.gameHeight    altura interna da cena, em pixels do jogo
 * @param {(inset: number) => void} options.onChange  recebe a altura coberta, em pixels do jogo
 * @returns {() => void} para de medir
 */
export function watchDialogInset({ stage, dialog, gameHeight, onChange }) {
  let last = 0;

  function measure() {
    // offset*: posição sem contar a animação de entrada da caixa (os dois têm o mesmo pai).
    const stageBottom = stage.offsetTop + stage.offsetHeight;
    const overlaps = !dialog.hidden && stage.offsetHeight > 0 && dialog.offsetHeight > 0 && dialog.offsetTop < stageBottom;
    const inset = overlaps ? Math.round((stageBottom - dialog.offsetTop) * (gameHeight / stage.offsetHeight)) : 0;
    if (inset === last) return;
    last = inset;
    onChange(inset);
  }

  const observer = new ResizeObserver(measure);
  observer.observe(stage);
  observer.observe(dialog);
  return () => observer.disconnect();
}
