/**
 * Preparo da cena do mapa no Phaser (usado por worldScene.js): peças do atlas,
 * câmera que segue o Noa, transição suave entre mapas e cursor sobre lugares.
 * Com "Reduzir animações", a câmera não desliza e não há transição.
 */

import { ATLAS_FRAMES, TILE_SIZE } from '../../data/world/atlas.js';
import { ATLAS_KEY } from './mapView.js';
import { tileOf } from './grid.js';

export const FADE_MS = 200;

/** Registra cada peça do atlas pelo nome (uma vez por jogo). */
export function registerAtlasFrames(scene) {
  const texture = scene.textures.get(ATLAS_KEY);
  Object.entries(ATLAS_FRAMES).forEach(([name, [x, y, w, h]]) => {
    if (!texture.has(name)) texture.add(name, 0, x, y, w, h);
  });
}

/**
 * Câmera seguindo o Noa. Mapa menor que a visão (casa, escola): fica no meio,
 * com a cor de fundo em volta.
 */
export function followWithCamera(scene, { model, background, target, reduced }) {
  const camera = scene.cameras.main;
  if (background) camera.setBackgroundColor(background);
  const mapWidth = model.cols * TILE_SIZE;
  const mapHeight = model.rows * TILE_SIZE;
  camera.setBounds(
    Math.min(0, Math.floor((mapWidth - camera.width) / 2)), Math.min(0, Math.floor((mapHeight - camera.height) / 2)),
    Math.max(mapWidth, camera.width), Math.max(mapHeight, camera.height),
  ).setRoundPixels(true);
  camera.startFollow(target, true, reduced ? 1 : 0.2, reduced ? 1 : 0.2);
  if (!reduced) camera.fadeIn(FADE_MS);
}

/** Escurece a tela e depois chama `then` (sem transição com "Reduzir animações"). */
export function fadeOutThen(scene, reduced, then) {
  if (reduced) { then(); return; }
  scene.cameras.main.once('camerafadeoutcomplete', then);
  scene.cameras.main.fadeOut(FADE_MS);
}

/** Mãozinha do mouse sobre lugares e portas; avisa qual lugar está sob o ponteiro. */
export function trackHover(scene, model, onHover) {
  scene.input.on('pointermove', (pointer) => {
    const tile = tileOf({ x: pointer.worldX, y: pointer.worldY });
    const spot = model.inside(tile) ? model.spotAt(tile) : null;
    onHover(spot);
    scene.game.canvas.style.cursor = spot || (model.inside(tile) && model.doorAt(tile)) ? 'pointer' : 'default';
  });
}
