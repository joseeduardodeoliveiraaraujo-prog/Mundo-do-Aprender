/**
 * Brinquedos do parquinho (balanço e gangorra): quando a criança leva o Noa até um deles,
 * o Noa brinca uma vez e volta a ficar de pé ao lado.
 *
 * O lugar descreve a brincadeira em `ride` (tools/maps/maps_design.py):
 *   steps    quadros do atlas de uma ida e volta (desenhados por tools/atlas/playground.py,
 *            do mesmo tamanho do brinquedo parado)
 *   times    quantas idas e voltas
 *   still    o único quadro mostrado com "Reduzir animações" (parado, por alguns segundos)
 *   partner  lugar de quem brinca junto: o desenho dessa pessoa sai do mapa enquanto isso
 *
 * Nada se repete sozinho: cada brincadeira começa com uma ação da criança e termina sozinha
 * (ou antes, se a criança mexer o Noa). Usa o relógio da cena: para quando o jogo pausa e
 * some ao trocar de mapa.
 */

const FRAME_MS = 280;  // cada quadro da ida e volta (calmo)
const STILL_MS = 2200; // "Reduzir animações": quanto tempo o Noa fica sentado

/**
 * @param {Object} scene  cena Phaser do mapa
 * @param {Object} options
 * @param {Object} options.view    createMapView (pictureOf, setSpotVisible)
 * @param {Object} options.walker  createFreeWalker (setVisible)
 * @param {() => boolean} options.isReduced
 */
export function createRides(scene, { view, walker, isReduced }) {
  let current = null; // { picture, art, partner, timer }

  function finish() {
    if (!current) return;
    const { picture, art, partner, timer } = current;
    current = null;
    timer.remove(false);
    if (picture.active) picture.setFrame(art);
    if (partner) view.setSpotVisible(partner, true);
    walker.setVisible(true);
  }

  return {
    /** O Noa brinca no brinquedo do lugar. @returns {boolean} false se o lugar não tem brincadeira */
    play(spot) {
      finish();
      const picture = view.pictureOf(spot.id);
      if (!spot.ride || !picture) return false;
      const { steps, times = 1, still, partner } = spot.ride;
      const reduced = isReduced();
      // Termina no primeiro quadro, que tem o brinquedo na mesma posição do desenho parado.
      const frames = reduced ? [still] : Array.from({ length: times }, () => steps).flat().concat(steps[0]);
      let index = 0;
      const timer = scene.time.addEvent({
        delay: reduced ? STILL_MS : FRAME_MS,
        repeat: frames.length - 1,
        callback: () => {
          index += 1;
          if (index < frames.length) picture.setFrame(frames[index]);
          else finish();
        },
      });
      current = { picture, art: picture.frame.name, partner, timer };
      walker.setVisible(false);
      if (partner) view.setSpotVisible(partner, false);
      picture.setFrame(frames[0]);
      return true;
    },
    /** Para a brincadeira (o Noa desce do brinquedo). */
    stop: finish,
    get isPlaying() { return Boolean(current); },
  };
}
