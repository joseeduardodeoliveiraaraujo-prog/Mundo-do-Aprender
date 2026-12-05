/**
 * Cartões em pixel art da rotina e da comunicação: assets/images/cards/<nome>.png.
 * Cada um é uma cena de 48×40 (lugar, pessoas e o detalhe da ação), gerada por
 * tools/art/build_cards48.py. Aparecem em tamanhos inteiros (96×80, 144×120; 48×40
 * na faixa de cartões escolhidos) e sem borrar (regras `[src*="images/cards/"]` no CSS).
 */

export const cardImage = (name) => `assets/images/cards/${name}.png`;
