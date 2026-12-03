/**
 * audio.js — reprodução de sons curtos (ex.: sons de animais).
 *
 * Regras (AGENTS.md):
 * - Só toca com a preferência "Sons ligados" ativa e após ação da criança.
 * - Volume moderado e um som por vez (o novo interrompe o anterior).
 * - Sem arquivo de som, nada toca (a forma escrita, ex.: "Muuu!", fica na tela).
 *   Se não puder tocar, avisa sem erro.
 */

import { getSettings, onSettingsChange } from './settings.js';

const VOLUME = 0.6;
let currentAudio = null;

/** Interrompe o som em andamento. */
export function stopSound() {
  if (currentAudio) {
    currentAudio.pause();
    currentAudio = null;
  }
}

/**
 * @param {Object} sound
 * @param {string|null} [sound.file]   arquivo local (relativo ao index.html) ou null
 * @returns {Promise<'file' | 'muted' | 'unavailable'>}
 */
export async function playSound({ file = null } = {}) {
  stopSound();
  if (!getSettings().soundEnabled) return 'muted';

  if (file) {
    try {
      const audio = new Audio(file);
      audio.volume = VOLUME;
      currentAudio = audio;
      await audio.play();
      return 'file';
    } catch {
      currentAudio = null; // arquivo ausente ou bloqueado
    }
  }

  return 'unavailable';
}

onSettingsChange((settings) => {
  if (!settings.soundEnabled) stopSound();
});
