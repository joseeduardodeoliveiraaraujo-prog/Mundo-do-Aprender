/**
 * Mede quanto da parte de baixo do mapa a caixa de conversa cobre e avisa a cena, para a câmera subir e o Noa continuar à vista
 * (worldCamera.js → setCameraInset).
 *
 * Em telas largas ela fica por cima do mapa (css/quest-overlay.css); no celular fica
 * embaixo dele e o valor é zero. O painel de objetivo não entra aqui: fica na coluna ao
 * lado do mapa (ou embaixo dele). Mede de novo quando a caixa abre, fecha ou muda de tamanho (outra fala, tamanho do texto, giro do tablet).
 */

/**
 * @param {Object} options
 * @param {HTMLElement} options.stage    palco do mapa
 * @param {HTMLElement[]} options.panels  caixa de conversa (irmã do palco)
 * @param {number} options.gameHeight    altura interna da cena, em pixels do jogo
 * @param {(inset: number) => void} options.onChange  recebe a altura coberta, em pixels do jogo
 * @returns {() => void} para de medir
 */
export function watchDialogInset({ stage, panels, gameHeight, onChange }) {
  let last = 0;

  function measure() {
    // offset*: posição sem contar a animação de entrada da caixa (os dois têm o mesmo pai).
    const stageBottom = stage.offsetTop + stage.offsetHeight;
    const covered = panels.map((panel) => {
      const overlaps = !panel.hidden && stage.offsetHeight > 0 && panel.offsetHeight > 0 && panel.offsetTop < stageBottom;
      return overlaps ? stageBottom - panel.offsetTop : 0;
    });
    const inset = stage.offsetHeight > 0 ? Math.round(Math.max(...covered) * (gameHeight / stage.offsetHeight)) : 0;
    if (inset === last) return;
    last = inset;
    onChange(inset);
  }

  const observer = new ResizeObserver(measure);
  observer.observe(stage);
  panels.forEach((panel) => observer.observe(panel));
  return () => observer.disconnect();
}
