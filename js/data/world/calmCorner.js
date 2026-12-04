/**
 * "Cantinho da calma" do Bairro do Noa (somente dados): uma pausa que a criança abre a
 * qualquer momento, até no meio de um desafio (js/games/world/calmCorner.js).
 *
 * O jogo para enquanto o cantinho está aberto. Nada muda sozinho: cada passo só avança
 * quando a criança toca em "Próximo". Sem som, sem tempo e sem certo ou errado.
 *
 * ideas: { id, label, card (nome em assets/images/cards/), steps: string[], repeat?, breath? }
 *   repeat   quantas vezes os passos se repetem (ex.: 3 respirações)
 *   breath   mostra o círculo que cresce ao puxar o ar e diminui ao soltar (passos pares/ímpares)
 */

export const calmCornerData = Object.freeze({
  button: 'Cantinho da calma',
  title: 'Cantinho da calma',
  intro: 'O jogo está parado. Fique aqui o tempo que precisar. Nada do que você fez se perde.',
  image: Object.freeze({
    src: 'assets/images/emotions/scenes/calm-corner.svg',
    alt: 'Um cantinho calmo de uma sala, com janela, pufe verde, mesinha e estante.',
  }),
  choose: 'O que pode ajudar agora? Escolha uma ideia.',
  back: 'Voltar ao jogo',
  otherIdea: 'Escolher outra ideia',
  next: 'Próximo',
  stepOf: 'Passo {n} de {total}',
  done: 'Muito bem. Você pode fazer de novo, escolher outra ideia ou voltar ao jogo.',
  again: 'Fazer de novo',
  ideas: Object.freeze([
    Object.freeze({
      id: 'breathe',
      label: 'Respirar devagar',
      card: 'rest',
      breath: true,
      repeat: 3,
      steps: Object.freeze([
        'Puxe o ar pelo nariz, devagar. A barriga enche.',
        'Solte o ar pela boca, devagar. A barriga esvazia.',
      ]),
    }),
    Object.freeze({
      id: 'quiet',
      label: 'Ficar em silêncio',
      card: 'quiet',
      steps: Object.freeze([
        'Fique quieto um pouco. Se quiser, feche os olhos.',
        'Conte devagar até 5, usando os dedos.',
      ]),
    }),
    Object.freeze({
      id: 'water',
      label: 'Beber água',
      card: 'water',
      steps: Object.freeze([
        'Pegue um copo de água ou peça para um adulto.',
        'Beba devagar, em goles pequenos.',
      ]),
    }),
    Object.freeze({
      id: 'help',
      label: 'Pedir ajuda',
      card: 'call-adult',
      steps: Object.freeze([
        'Chame um adulto. Você pode mostrar este cartão para ele.',
        'Diga ou mostre o que está difícil agora.',
      ]),
    }),
  ]),
});
