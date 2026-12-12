/**
 * Missões com peças (somente dados). Viram missões no mapa pelo tradutor
 * js/games/world/quest/adapters/emotions.js.
 *
 *   matchEmotions  levar um rosto até cada personagem.
 *                  pieces: ids de emoção; cards: [{ id, name, image, situation,
 *                  accepts, fits: { [emoção]: fala }, otherwise, hint }]
 *                  Cada personagem RESPONDE quando recebe um rosto. Só aceita
 *                  um rosto de `accepts`; com os outros, dá a pista.
 *   arrangeScene   arrumar o cantinho: levar objetos até ele.
 *                  items: [{ id, label, image, helps, reaction }]
 *                  Cada objeto RESPONDE quando é colocado (reaction).
 *
 * Não há limite de missões: para criar outra, acrescente um objeto com um
 * desses tipos e inclua-o na lista de atividades em ../emotions.js.
 */

const FACES = 'assets/images/emotions/faces';
const SCENES = 'assets/images/emotions/scenes';
const OBJECTS = 'assets/images/emotions/objects';

export const matchFeelingsMission = Object.freeze({
  id: 'emotions-match-feelings',
  type: 'matchEmotions',
  part: 'situation',
  title: 'Cada um com seu sentimento',
  instruction: 'Segure um rosto e arraste até o balão de um amigo. Solte e veja o que ele responde.',
  pieces: ['sadness', 'fear', 'calm', 'happiness'],
  cards: [
    {
      id: 'marina',
      name: 'Marina',
      image: `${SCENES}/lost-toy.svg`,
      situation: 'Perdeu o ursinho favorito.',
      accepts: ['sadness'],
      fits: { sadness: 'É isso. Estou triste porque meu ursinho sumiu.' },
      otherwise: 'Hum... acho que não. Meu ursinho favorito sumiu.',
      hint: 'Marina perdeu algo de que gostava muito.',
    },
    {
      id: 'davi',
      name: 'Tom',
      image: `${SCENES}/loud-noise.svg`,
      situation: 'Ouviu um BUM no meio da noite.',
      accepts: ['fear'],
      fits: { fear: 'É isso. Aquele barulho me deu medo.' },
      otherwise: 'Hum... acho que não. O barulho foi muito alto e de repente.',
      hint: 'Tom ouviu um barulho muito alto, no escuro.',
    },
    {
      id: 'pedro',
      name: 'Pedro',
      image: `${SCENES}/calm-music.svg`,
      situation: 'Ouve sua música preferida, bem baixinho.',
      accepts: ['calm', 'happiness'],
      fits: {
        calm: 'É isso. Estou calmo, descansando com a minha música.',
        happiness: 'É isso também. Fico feliz ouvindo a música de que gosto.',
      },
      otherwise: 'Hum... acho que não. Estou descansando e ouvindo música.',
      hint: 'Pedro está descansando e ouvindo a música de que mais gosta.',
    },
  ],
  success: 'Você ajudou cada amigo a mostrar o que sente. Um rosto ficou sobrando: tudo bem!',
});

export const calmCornerMission = Object.freeze({
  id: 'emotions-calm-corner',
  type: 'arrangeScene',
  part: 'calm',
  title: 'O cantinho da calma',
  instruction: 'Arrume o cantinho da calma. Toque em um objeto e depois em um lugar com +.',
  items: [
    { id: 'cushion', label: 'Almofada', image: `${OBJECTS}/cushion.svg`, helps: true, reaction: 'A almofada é macia. Dá para abraçar quando o coração fica apertado.' },
    { id: 'headphones', label: 'Fones', image: `${OBJECTS}/headphones.svg`, helps: true, reaction: 'Os fones deixam os barulhos mais baixinhos.' },
    { id: 'drum', label: 'Tambor', image: `${OBJECTS}/drum.svg`, helps: false, reaction: 'O tambor faz muito barulho. Para se acalmar, sons baixinhos ajudam mais. Você pode devolvê-lo para a caixa.' },
    { id: 'book', label: 'Livro', image: `${OBJECTS}/book.svg`, helps: true, reaction: 'Olhar um livro devagar ajuda a respirar com calma.' },
    { id: 'squeezeBall', label: 'Bolinha de apertar', image: `${OBJECTS}/squeeze-ball.svg`, helps: true, reaction: 'Apertar e soltar a bolinha ajuda o corpo a relaxar.' },
  ],
  success: 'O cantinho da calma está pronto! Quando precisar, um cantinho assim pode ajudar você a se acalmar.',
});
