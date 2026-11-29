/**
 * Celebração da estrela ganha, no mapa: uma estrelinha (a do marcador de "feito") sobe devagar
 * do lugar e some, e quatro brilhinhos se afastam dela. Acontece uma vez (cerca de 1 s),
 * sem piscar; com "Reduzir animações" não acontece (só o contador de estrelas muda).
 * Os objetos se apagam sozinhos no fim; se a cena fechar antes, o Phaser os destrói.
 */

const RISE = 16;          // pixels que a estrela sobe
const RISE_MS = 1200;
const FADE_DELAY_MS = 500; // a estrela fica inteira na primeira parte da subida
const SPARKLE_DISTANCE = 7;
const SPARKLE_MS = 650;
const SPARKLE_COLOR = 0xfff1a8;
const DIAGONALS = [[-1, -1], [1, -1], [-1, 1], [1, 1]];

/**
 * @param {Object} scene   cena do mapa
 * @param {Object} marker  marcador do lugar (imagem com origem no canto; pode ainda mostrar "!",
 *   se o lugar tiver mais atividades)
 */
export function celebrateStar(scene, marker) {
  if (scene.registry.get('reduceMotion')) return;
  const depth = marker.depth + 1;
  const frame = scene.registry.get('highContrast') ? 'markDoneHc' : 'markDone';
  const star = scene.add.image(marker.x, marker.y, marker.texture.key, frame).setOrigin(0).setDepth(depth);
  scene.tweens.add({ targets: star, y: marker.y - RISE, duration: RISE_MS, ease: 'Sine.easeOut' });
  scene.tweens.add({
    targets: star, alpha: 0, delay: FADE_DELAY_MS, duration: RISE_MS - FADE_DELAY_MS, ease: 'Sine.easeIn',
    onComplete: () => star.destroy(),
  });
  const cx = Math.round(marker.x + marker.width / 2);
  const cy = Math.round(marker.y + marker.height / 2);
  DIAGONALS.forEach(([dx, dy]) => {
    const sparkle = scene.add.rectangle(cx, cy, 2, 2, SPARKLE_COLOR).setDepth(depth);
    scene.tweens.add({
      targets: sparkle, x: cx + dx * SPARKLE_DISTANCE, y: cy + dy * SPARKLE_DISTANCE, alpha: 0,
      duration: SPARKLE_MS, ease: 'Sine.easeOut', onComplete: () => sparkle.destroy(),
    });
  });
}
