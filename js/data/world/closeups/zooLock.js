/**
 * Cena de perto do cadeado do zoológico: o quebra-cabeça que abre o portão (lugar com
 * `gate: 'zoo'` no mapa do bairro). Não dá estrela; resolvido uma vez, fica aberto.
 *
 * A placa do cadeado tem as sombras de três animais da savana. A criança leva cada medalha até
 * a sombra do mesmo formato. A vaca não é da savana: volta com uma explicação. Medalha na sombra
 * errada volta com uma pista (que diz qual animal cabe onde). Sem tempo e sem erro.
 *
 * Formato de uma cena: ./sink.js; de um quebra-cabeça de caminho: ./bridge.js.
 * Imagens: tools/closeup/draw_zoo_lock.py (os animais vêm do atlas do mapa). Cena de 384×256,
 * o dobro das outras, para caberem os animais do zoológico (até 32 px de arte).
 */

const SLOT_Y = 20;
const SLOTS = Object.freeze({ lion: 60, giraffe: 154, elephant: 248 });
const TOKEN_Y = 152;
const NAMES = Object.freeze({ lion: 'o leão', giraffe: 'a girafa', elephant: 'o elefante' });
const PLACES = Object.freeze({ lion: 'primeira sombra', giraffe: 'sombra do meio', elephant: 'última sombra' });
const how = 'Compare o formato do animal com o formato da sombra.';
const cowHint = 'A vaca mora na fazendinha. Ela não é um animal da savana.';

/** Medalha certa: vai para a sombra e fica presa. */
const fit = (animal) => ({
  id: `token-${animal}`, label: NAMES[animal].slice(2).replace(/^./, (c) => c.toUpperCase()),
  do: { drag: `token-${animal}`, to: `slot-${animal}` }, how,
  reaction: `Encaixou! A sombra é d${NAMES[animal]}.`,
  hint: `Experimente ${NAMES[animal]} na ${PLACES[animal]}.`,
  effects: [{ moveTo: `token-${animal}`, x: SLOTS[animal], y: SLOT_Y }, { lock: `token-${animal}` }, { sparkles: 2, on: `token-${animal}` }],
});

/** A vaca em qualquer sombra: não serve (volta para a grama). */
const cow = (animal) => ({ id: `cow-${animal}`, label: 'Vaca', do: { drag: 'token-cow', to: `slot-${animal}` }, ok: false, hint: cowHint });

export const zooGate = Object.freeze({
  intro: 'O portão do zoológico tem um cadeado com sombras de animais. Vamos pôr cada animal na sua sombra?',
  success: 'O cadeado abriu! Agora dá para entrar no zoológico.',
  goal: 'Abra o cadeado: arraste cada animal até a sombra do mesmo formato.',
  closeup: Object.freeze({
    id: 'zoo-lock',
    folder: 'assets/images/world/closeup/zoo-lock',
    width: 384,
    height: 256,
    images: ['background', 'slot-lion', 'slot-giraffe', 'slot-elephant', 'token-lion', 'token-giraffe', 'token-elephant', 'token-cow'],
    label: 'O portão do zoológico visto de perto: um cadeado com três sombras de animais. Na grama, medalhas com animais.',
    pieces: [
      { id: 'slot-lion', image: 'slot-lion', x: SLOTS.lion, y: SLOT_Y, label: 'Primeira sombra, com juba grande e cauda' },
      { id: 'slot-giraffe', image: 'slot-giraffe', x: SLOTS.giraffe, y: SLOT_Y, label: 'Sombra do meio, com pescoço comprido' },
      { id: 'slot-elephant', image: 'slot-elephant', x: SLOTS.elephant, y: SLOT_Y, label: 'Última sombra, com tromba e orelhas grandes' },
      { id: 'token-elephant', image: 'token-elephant', x: 28, y: TOKEN_Y, label: 'Elefante', draggable: true },
      { id: 'token-cow', image: 'token-cow', x: 120, y: TOKEN_Y, label: 'Vaca', draggable: true },
      { id: 'token-lion', image: 'token-lion', x: 212, y: TOKEN_Y, label: 'Leão', draggable: true },
      { id: 'token-giraffe', image: 'token-giraffe', x: 304, y: TOKEN_Y, label: 'Girafa', draggable: true },
    ],
  }),
  tasks: [fit('lion'), fit('giraffe'), fit('elephant'), cow('lion'), cow('giraffe'), cow('elephant')],
  /** Botões "escolher e pôr" (teclado e quem não arrasta): o animal e a sombra são escolhidos separados. */
  choose: {
    pieces: ['token-elephant', 'token-cow', 'token-lion', 'token-giraffe'],
    targets: ['slot-lion', 'slot-giraffe', 'slot-elephant'],
  },
});
