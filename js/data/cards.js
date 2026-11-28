/**
 * Cartões em pixel art (32×32) da rotina e da comunicação: assets/images/cards/<nome>.png,
 * desenhados por tools/art/draw_cards.py. Aparecem em tamanhos inteiros (64 px, 128 px)
 * e sem borrar (regras `[src*="images/cards/"]` no CSS).
 */

export const cardImage = (name) => `assets/images/cards/${name}.png`;
