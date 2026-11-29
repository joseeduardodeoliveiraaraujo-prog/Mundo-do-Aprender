/**
 * Movimento de ambiente do mapa: o vento nas copas, as pessoas olhando em volta e os animais.
 *
 * Cada árvore fica parada a maior parte do tempo e, de vez em quando, a copa se inclina
 * 1 pixel numa rajada curta (quadro '<art>Wind' do atlas, tools/atlas/wind.py) e volta.
 * Cada uma tem o seu ritmo e começa num ponto diferente, para não balançarem juntas.
 * As pessoas, de vez em quando, olham para um lado (quadros '<art>-left/-right') e voltam a
 * olhar para a frente. Os animais, de vez em quando, fazem um gesto curto (quadro '<art>Idle':
 * deitar, bicar, abanar a cauda ou o rabo, abrir as orelhas).
 * Quem está perto do Noa fica quieto (a pessoa já se virou para ele: mapView.face).
 *
 * É a exceção às "animações em loop" do AGENTS.md (seção 6): lento, 1 pixel, sem piscar.
 * Para tudo com "Reduzir animações" (volta ao desenho parado) e quando o jogo pausa
 * (a cena não chama `update`). Sem timers nem tweens: nada a limpar ao trocar de mapa.
 */

import { ATLAS_FRAMES } from '../../data/world/atlas.js';

const CYCLE_MS = { min: 3000, max: 5500 }; // uma rajada por ciclo
const GUST = 0.35;                         // parte do ciclo com a copa inclinada
const LOOK_CYCLE_MS = { min: 6000, max: 10000 }; // uma olhada por ciclo
const LOOK_MS = 1500;                            // quanto tempo a pessoa fica olhando para o lado
const SIDES = ['left', 'right'];
const GESTURE_CYCLE_MS = { min: 5000, max: 9000 }; // um gesto por ciclo
const GESTURE_MS = 800;                            // duração do gesto

const between = ({ min, max }) => min + Math.random() * (max - min);

export function createAmbient() {
  const swaying = [];
  const people = [];
  const animals = [];

  return {
    /** Registra uma peça do mapa; só balança se o atlas tiver o quadro '<art>Wind'. */
    add(image, art) {
      if (!ATLAS_FRAMES[`${art}Wind`]) return;
      const cycle = between(CYCLE_MS);
      swaying.push({ image, frames: [art, `${art}Wind`], cycle, offset: Math.random() * cycle, shown: 0 });
    },
    /** Registra uma pessoa do mapa (lugar `id`); só olha em volta se o atlas tiver os quadros de lado. */
    addPerson(id, image, art) {
      if (!SIDES.every((side) => ATLAS_FRAMES[`${art}-${side}`])) return;
      const cycle = between(LOOK_CYCLE_MS);
      people.push({ id, image, art, cycle, offset: Math.random() * cycle, first: Math.floor(Math.random() * 2), shown: art });
    },
    /** Registra um animal do mapa (lugar `id`); só faz gesto se o atlas tiver o quadro '<art>Idle'. */
    addAnimal(id, image, art) {
      const gesture = `${art}Idle`;
      if (!ATLAS_FRAMES[gesture]) return;
      const cycle = between(GESTURE_CYCLE_MS);
      animals.push({ id, image, art, gesture, cycle, offset: Math.random() * cycle, shown: '' });
    },
    /**
     * Chamado a cada quadro com o tempo da cena; troca o desenho só quando muda.
     * @param {string|null} quietId  lugar perto do Noa (essa pessoa não olha em volta)
     */
    update(time, reduced, quietId = null) {
      swaying.forEach((item) => {
        const index = !reduced && (time + item.offset) % item.cycle < item.cycle * GUST ? 1 : 0;
        if (index === item.shown) return;
        item.shown = index;
        item.image.setFrame(item.frames[index]);
      });
      people.forEach((person) => {
        if (person.id === quietId || !person.image.active) { person.shown = null; return; }
        const at = time + person.offset;
        const looking = !reduced && at % person.cycle < LOOK_MS;
        const frame = looking ? `${person.art}-${SIDES[(Math.floor(at / person.cycle) + person.first) % 2]}` : person.art;
        if (frame === person.shown) return;
        person.shown = frame;
        person.image.setFrame(frame);
      });
      animals.forEach((animal) => {
        if (!animal.image.active) return;
        // Perto do Noa (ou com "Reduzir animações") o animal fica na pose normal.
        const acting = !reduced && animal.id !== quietId && (time + animal.offset) % animal.cycle < GESTURE_MS;
        const state = `${acting}`;
        if (state === animal.shown) return;
        animal.shown = state;
        animal.image.setFrame(acting ? animal.gesture : animal.art);
      });
    },
  };
}
