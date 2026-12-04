/**
 * Desenho de um lugar do mapa fora do canvas (agenda, álbum): recorta a imagem do atlas
 * e amplia em números inteiros, para a pixel art continuar nítida. Decorativo: o nome do
 * lugar sempre aparece ao lado, em texto.
 */

import { el } from '../../components/dom.js';
import { ATLAS_FRAMES, ATLAS_SRC } from '../../data/world/atlas.js';

const ATLAS_SIZE = [512, 318]; // tamanho de assets/images/world/atlas.png

/**
 * @param {string} name  nome da imagem em ATLAS_FRAMES (ex.: spot.art)
 * @param {number} [box] lado da caixa, em px; o desenho cresce até caber
 * @returns {HTMLElement}
 */
export function createAtlasArt(name, box = 64) {
  const frame = el('span', { className: 'atlas-art', attrs: { 'aria-hidden': 'true' } });
  frame.style.width = `${box}px`;
  frame.style.height = `${box}px`;
  const source = ATLAS_FRAMES[name];
  if (!source) return frame;
  const [x, y, width, height] = source;
  const scale = Math.max(1, Math.floor(box / Math.max(width, height)));
  const image = el('span', { className: 'atlas-art__image' });
  Object.assign(image.style, {
    width: `${width * scale}px`,
    height: `${height * scale}px`,
    backgroundImage: `url("${ATLAS_SRC}")`,
    backgroundSize: `${ATLAS_SIZE[0] * scale}px ${ATLAS_SIZE[1] * scale}px`,
    backgroundPosition: `${-x * scale}px ${-y * scale}px`,
  });
  frame.append(image);
  return frame;
}
