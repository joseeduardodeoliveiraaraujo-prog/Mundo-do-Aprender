/**
 * Cartão da cena de perto, desenhado uma vez num canvas do Phaser (imagem `card:<id>`).
 * Sempre 48×56 px do jogo (cabe nas casas do quadro da rotina).
 *
 * Dois formatos:
 * - Cena em pixel art de 48×40 (assets/images/cards/): a cena ocupa a parte de cima,
 *   1 pixel da arte = 1 px do jogo, com contorno fino; embaixo, uma faixa clara e a
 *   sombra, como o cartão de resposta do jogo.
 * - Pictograma (SVG): moldura na grade da cena do quadro (1 pixel de arte = 4 px do
 *   jogo), com o desenho no meio.
 * Contorno de 1 pixel, cantos em degrau, sem suavização.
 */

const WIDTH = 48; // px do jogo
const HEIGHT = 56;
const COLORS = Object.freeze({ outline: '#6b4b5b', fill: '#fffaf0', shade: '#ead9c0' });

/** Cor de cada pixel da moldura numa grade de `cols × rows` (null = transparente; 'art' = deixa a cena). */
function frameColor(col, row, cols, rows, artRows = 0) {
  const lastCol = cols - 1;
  const lastRow = rows - 1;
  const edgeX = col === 0 || col === lastCol;
  const edgeY = row === 0 || row === lastRow;
  if (edgeX && edgeY) return null; // canto de fora: vazio
  const innerCorner = (col === 1 || col === lastCol - 1) && (row === 1 || row === lastRow - 1);
  if (edgeX || edgeY || innerCorner || (artRows && row === artRows)) return COLORS.outline;
  if (row < artRows) return 'art';
  return row === lastRow - 1 ? COLORS.shade : COLORS.fill;
}

/** Pinta a moldura; `art` (cena já desenhada) fica onde a grade diz 'art'. */
function paintFrame(context, cell, cols, rows, artRows) {
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      const color = frameColor(col, row, cols, rows, artRows);
      if (color === 'art') continue;
      if (!color) {
        context.clearRect(col * cell, row * cell, cell, cell);
        continue;
      }
      context.fillStyle = color;
      context.fillRect(col * cell, row * cell, cell, cell);
    }
  }
}

/**
 * @param {Object} scene  cena Phaser (a imagem `id` já carregada: PNG no tamanho real, SVG com `width × detail` px)
 * @param {(name: string) => string} key  nome da imagem na cena
 * @param {{ id: string, src: string, width: number, height?: number }} svg  tamanho do desenho, em px do jogo
 * @param {number} [detail=1]  pixels da imagem por pixel do jogo (a peça usa escala 1/detail)
 */
export function makeCard(scene, key, { id, src, width, height = width }, detail = 1) {
  const texture = scene.textures.createCanvas(key(`card:${id}`), WIDTH * detail, HEIGHT * detail);
  const context = texture.getContext();
  const picture = scene.textures.get(key(id)).getSourceImage();
  context.imageSmoothingEnabled = false; // pixel art ampliada sem borrar
  if (src.endsWith('.png')) {
    // Cena: ocupa a largura toda, em cima; a moldura fina passa por cima da borda da cena.
    context.drawImage(picture, 0, 0, width * detail, height * detail);
    paintFrame(context, detail, WIDTH, HEIGHT, height);
  } else {
    const cell = 4 * detail;
    paintFrame(context, cell, WIDTH / 4, HEIGHT / 4, 0);
    const size = width * detail;
    const x = (WIDTH * detail - size) / 2;
    const y = ((HEIGHT - 4) * detail - size) / 2; // centrado acima da faixa de sombra
    context.drawImage(picture, x, y, size, size);
  }
  texture.refresh();
}
