/**
 * soundEffects.js — efeitos curtos do jogo e sons gravados dos animais (Web Audio).
 *
 * Regras (AGENTS.md):
 * - Só toca com "Sons ligados"; os efeitos também respeitam "Efeitos do jogo".
 * - Sempre em resposta a uma ação da criança (pegar, pôr, achar, ganhar estrela, passar pela porta).
 * - Volume moderado; nada de som de erro (resposta que não serve não tem efeito).
 * - Os efeitos não interrompem a voz das falas (speech.js) e podem se sobrepor entre si.
 *   Som de animal é um por vez; quem chama pode esperar ele acabar para ler a fala.
 * - Sem Web Audio, sem arquivo ou com som desligado: nada acontece, sem erro.
 *
 * Efeitos: assets/sounds/effects/<nome>.wav (tools/audio/make_effects.py).
 */

import { getSettings, onSettingsChange } from './settings.js';

const EFFECTS_DIR = 'assets/sounds/effects';
export const EFFECTS = Object.freeze(['select', 'pick', 'place', 'found', 'star', 'unlock', 'door']);
const EFFECT_VOLUME = 0.5;
const CLIP_VOLUME = 0.6;

let context = null;
const buffers = new Map(); // url → Promise<AudioBuffer|null>
let clip = null; // { source, stopped }

const soundOn = () => getSettings().soundEnabled;
const effectsOn = () => soundOn() && getSettings().effectsEnabled;

function audioContext() {
  const AudioContextClass = window.AudioContext ?? window.webkitAudioContext;
  if (!AudioContextClass) return null;
  context ??= new AudioContextClass();
  if (context.state === 'suspended') context.resume().catch(() => {});
  return context;
}

function load(ctx, url) {
  if (!buffers.has(url)) {
    buffers.set(url, fetch(url)
      .then((response) => (response.ok ? response.arrayBuffer() : Promise.reject(new Error(url))))
      .then((data) => ctx.decodeAudioData(data))
      .catch(() => null));
  }
  return buffers.get(url);
}

function start(ctx, buffer, volume) {
  const source = ctx.createBufferSource();
  const gain = ctx.createGain();
  gain.gain.value = volume;
  source.buffer = buffer;
  source.connect(gain).connect(ctx.destination);
  source.start();
  return source;
}

/** Toca um efeito (um dos nomes de EFFECTS). Na primeira vez, carrega todos. */
export async function playEffect(name) {
  if (!effectsOn()) return;
  const ctx = audioContext();
  if (!ctx) return;
  if (buffers.size === 0) EFFECTS.forEach((effect) => load(ctx, `${EFFECTS_DIR}/${effect}.wav`));
  const buffer = await load(ctx, `${EFFECTS_DIR}/${name}.wav`);
  if (buffer && effectsOn()) start(ctx, buffer, EFFECT_VOLUME);
}

/** Para o som de animal que estiver tocando. */
export function stopClip() {
  if (!clip) return;
  clip.stopped = true;
  try { clip.source.stop(); } catch { /* já tinha acabado */ }
  clip = null;
}

/**
 * Toca uma gravação curta (som de animal), uma por vez.
 * @param {string|null} url
 * @returns {Promise<boolean>} true quando tocou até o fim; false se não tocou ou foi interrompida
 */
export async function playClip(url) {
  stopClip();
  if (!url || !soundOn()) return false;
  const ctx = audioContext();
  if (!ctx) return false;
  const buffer = await load(ctx, url);
  if (!buffer || !soundOn()) return false;
  stopClip(); // outro som pode ter começado enquanto este carregava
  const current = { source: start(ctx, buffer, CLIP_VOLUME), stopped: false };
  clip = current;
  return new Promise((resolve) => {
    current.source.onended = () => {
      if (clip === current) clip = null;
      resolve(!current.stopped);
    };
  });
}

onSettingsChange((settings) => {
  if (!settings.soundEnabled) stopClip();
});
