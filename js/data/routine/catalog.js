/**
 * Catálogo do módulo "Minha Rotina" (somente dados): cartões e objetos.
 * Caminhos relativos ao index.html.
 */

import { cardImage } from '../cards.js';

/** Cartões em pixel art (js/data/cards.js, assets/images/cards/). */
export const image = cardImage;

/** Cartões de atividades do dia. */
export const cards = Object.freeze({
  wakeUp: { label: 'Acordar', image: image('wake-up') },
  hygiene: { label: 'Fazer a higiene', image: image('wash') },
  brushTeeth: { label: 'Escovar os dentes', image: image('toothbrush') },
  breakfast: { label: 'Tomar café', image: image('breakfast') },
  clothes: { label: 'Escolher a roupa', image: image('clothes') },
  school: { label: 'Ir à escola', image: image('school') },
  materials: { label: 'Organizar os materiais', image: image('materials') },
  homework: { label: 'Fazer a tarefa da escola', image: image('homework') },
  rest: { label: 'Descansar', image: image('rest') },
  backpack: { label: 'Preparar a mochila para amanhã', image: image('backpack') },
  play: { label: 'Brincar', image: image('play') },
  tidy: { label: 'Arrumar o quarto', image: image('tidy') },
  shower: { label: 'Tomar banho', image: image('shower') },
  sleep: { label: 'Dormir', image: image('sleep') },
});

/** Objetos que podem ir (ou não) na mochila. */
export const objects = Object.freeze({
  notebook: { label: 'Caderno de desenho', image: image('notebook') },
  pencil: { label: 'Lápis', image: image('pencil') },
  coloredPencils: { label: 'Lápis de cor', image: image('colored-pencils') },
  pencilCase: { label: 'Estojo', image: image('pencil-case') },
  waterBottle: { label: 'Garrafa de água', image: image('water-bottle') },
  snack: { label: 'Lanche', image: image('snack') },
  pillow: { label: 'Travesseiro', image: image('pillow') },
  videogame: { label: 'Controle de videogame', image: image('videogame') },
  sneakers: { label: 'Tênis', image: image('sneakers') },
  towel: { label: 'Toalhinha', image: image('towel') },
  cap: { label: 'Boné', image: image('cap') },
});
