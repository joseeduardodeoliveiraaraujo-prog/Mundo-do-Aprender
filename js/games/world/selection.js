/**
 * Destaque do lugar perto do Noa (ou sob o mouse), como nos jogos de pixel art:
 * um contorno claro de 1 pixel seguindo a forma do desenho e um pulinho único
 * da peça quando ela fica destacada. Nada pisca nem se repete; com "Reduzir
 * animações" não há pulinho. Alto contraste: contorno preto.
 * Lugar sem desenho próprio (ex.: parte do cenário): cantinhos em volta dos blocos.
 */

import { TILE_SIZE } from '../../data/world/atlas.js';

const TINT_FILL = 1; // Phaser.TintModes.FILL: a cópia vira só a silhueta, numa cor
const OFFSETS = [[-1, 0], [1, 0], [0, -1], [0, 1]];
const COLOR = 0xffde6b;
const COLOR_HC = 0x000000;
const HOP = 2;       // pixels do pulinho
const HOP_MS = 220;  // subida e descida
const CORNER = 4;    // tamanho dos cantinhos (px)

/**
 * @param {Object} scene  cena Phaser do mapa
 * @param {{ pictureOf: (id: string) => Object|undefined, depth: number }} options
 *   pictureOf: imagem principal do lugar; depth: profundidade dos cantinhos
 */
export function createSelection(scene, { pictureOf, depth }) {
  const corners = scene.add.graphics().setDepth(depth);
  let currentKey = null;
  let currentId = null;
  let outline = [];
  let hop = null; // { counter, picture, restY }

  const color = () => (scene.registry.get('highContrast') ? COLOR_HC : COLOR);

  function stopHop() {
    if (!hop) return;
    hop.counter.stop();
    if (hop.picture.active) hop.picture.y = hop.restY;
    hop = null;
  }

  function clear() {
    stopHop();
    outline.forEach((copy) => copy.destroy());
    outline = [];
    corners.clear();
  }

  /** Silhueta do desenho, 1 pixel para cada lado, logo atrás dele. */
  function drawOutline(picture) {
    outline = OFFSETS.map(([dx, dy]) => scene.add.image(picture.x + dx, picture.y + dy, picture.texture.key, picture.frame.name)
      .setOrigin(picture.originX, picture.originY).setScale(picture.scaleX, picture.scaleY)
      .setTint(color()).setTintMode(TINT_FILL).setDepth(picture.depth - 0.05));
  }

  function startHop(picture) {
    if (scene.registry.get('reduceMotion')) return;
    const restY = picture.y;
    const counter = scene.tweens.addCounter({
      from: 0, to: 1, duration: HOP_MS, ease: 'Linear',
      onUpdate: (tween) => {
        const lift = Math.round(HOP * Math.sin(Math.PI * tween.getValue()));
        picture.y = restY - lift;
        outline.forEach((copy, index) => { copy.y = restY + OFFSETS[index][1] - lift; });
      },
      onComplete: () => { picture.y = restY; hop = null; },
    });
    hop = { counter, picture, restY };
  }

  function drawCorners(spot) {
    const xs = spot.cells.map(({ x }) => x);
    const ys = spot.cells.map(({ y }) => y);
    const left = Math.min(...xs) * TILE_SIZE;
    const top = Math.min(...ys) * TILE_SIZE;
    const right = (Math.max(...xs) + 1) * TILE_SIZE;
    const bottom = (Math.max(...ys) + 1) * TILE_SIZE;
    corners.fillStyle(color(), 1);
    [[left, top, 1, 1], [right, top, -1, 1], [left, bottom, 1, -1], [right, bottom, -1, -1]].forEach(([x, y, sx, sy]) => {
      corners.fillRect(Math.min(x, x + sx * CORNER), sy > 0 ? y : y - 1, CORNER, 1);
      corners.fillRect(sx > 0 ? x : x - 1, Math.min(y, y + sy * CORNER), 1, CORNER);
    });
  }

  return {
    /** Destaca um lugar (null apaga). Chamado a cada quadro: só refaz quando algo muda. */
    show(spot) {
      const picture = spot ? pictureOf(spot.id) : null;
      const usable = picture?.active ? picture : null;
      const key = spot ? `${spot.id}|${usable?.frame.name ?? ''}|${scene.registry.get('highContrast') ? 'hc' : ''}` : null;
      if (key === currentKey) return;
      const isNewSpot = spot?.id !== currentId;
      clear();
      currentKey = key;
      currentId = spot?.id ?? null;
      if (!spot) return;
      if (!usable) { drawCorners(spot); return; }
      drawOutline(usable);
      if (isNewSpot) startHop(usable);
    },
  };
}
