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

/** Parte de baixo do mapa que a caixa de conversa pode cobrir, no máximo (o resto fica à vista). */
const MAX_INSET = 0.6;

/**
 * A caixa de conversa cobre `inset` pixels (do jogo) da parte de baixo da cena: a câmera
 * centra o Noa no espaço que sobra em cima e pode passar da borda de baixo do mapa.
 */
export function setCameraInset(scene, model, inset) {
  const camera = scene.cameras.main;
  const covered = Math.min(Math.max(0, inset), Math.floor(camera.height * MAX_INSET));
  const mapWidth = model.cols * TILE_SIZE;
  const mapHeight = model.rows * TILE_SIZE;
  camera.setBounds(
    Math.min(0, Math.floor((mapWidth - camera.width) / 2)), Math.min(0, Math.floor((mapHeight - camera.height) / 2)),
    Math.max(mapWidth, camera.width), Math.max(mapHeight, camera.height) + covered,
  );
  camera.setFollowOffset(0, -Math.round(covered / 2));
}

/** Tempo para a câmera subir ou descer quando a caixa de conversa abre, muda ou fecha. */
const INSET_MS = 500;
const insets = new WeakMap(); // cena → { value, tween }

/**
 * Leva a câmera até o novo `inset` devagar, uma vez (sem balanço). Com "Reduzir animações",
 * a câmera vai direto.
 */
export function slideCameraInset(scene, model, inset, reduced) {
  const state = insets.get(scene) ?? { value: 0, tween: null };
  insets.set(scene, state);
  state.tween?.stop();
  state.tween = null;
  if (reduced) {
    state.value = inset;
    setCameraInset(scene, model, inset);
    return;
  }
  state.tween = scene.tweens.add({
    targets: state, value: inset, duration: INSET_MS, ease: 'Sine.easeInOut',
    onUpdate: () => setCameraInset(scene, model, state.value),
  });
}

/**
 * Câmera seguindo o Noa. Mapa menor que a visão (casa, escola): fica no meio,
 * com a cor de fundo em volta.
 */
export function followWithCamera(scene, { model, background, target, reduced, inset = 0 }) {
  const camera = scene.cameras.main;
  if (background) camera.setBackgroundColor(background);
  camera.setRoundPixels(true);
  camera.startFollow(target, true, reduced ? 1 : 0.2, reduced ? 1 : 0.2);
  insets.set(scene, { value: inset, tween: null }); // mapa novo: já começa no lugar certo
  setCameraInset(scene, model, inset);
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
