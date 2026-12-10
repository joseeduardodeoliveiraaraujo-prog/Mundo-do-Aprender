/**
 * Pista "de perto": recorta uma parte de uma cena em pixel art (ex.: 48×40) e amplia em
 * pixels inteiros, sem borrar. Usado pelas missões de pistas (questRunner.js, passo `clues`).
 */

const MAX_WIDTH = 240;  // px: o recorte cabe na caixa de conversa
const MAX_HEIGHT = 150;
const images = new Map();

function loadImage(src) {
  if (!images.has(src)) {
    images.set(src, new Promise((resolve, reject) => {
      const image = new Image();
      image.addEventListener('load', () => resolve(image), { once: true });
      image.addEventListener('error', () => reject(new Error(`Imagem não encontrada: ${src}`)), { once: true });
      image.src = src;
    }));
  }
  return images.get(src);
}

/**
 * @param {string} src  cena (mesma origem do app)
 * @param {{ x: number, y: number, w: number, h: number }} area  em % da cena
 * @returns {Promise<string|null>}  imagem do recorte (data URL) ou null se a cena não carregar
 */
export async function cropScene(src, area) {
  try {
    const image = await loadImage(src);
    const x = Math.round((area.x * image.naturalWidth) / 100);
    const y = Math.round((area.y * image.naturalHeight) / 100);
    const width = Math.max(1, Math.round((area.w * image.naturalWidth) / 100));
    const height = Math.max(1, Math.round((area.h * image.naturalHeight) / 100));
    const scale = Math.max(1, Math.min(Math.floor(MAX_WIDTH / width), Math.floor(MAX_HEIGHT / height)));
    const canvas = document.createElement('canvas');
    canvas.width = width * scale;
    canvas.height = height * scale;
    const context = canvas.getContext('2d');
    context.imageSmoothingEnabled = false;
    context.drawImage(image, x, y, width, height, 0, 0, canvas.width, canvas.height);
    return canvas.toDataURL('image/png');
  } catch (error) {
    console.warn(error);
    return null;
  }
}
