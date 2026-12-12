/**
 * Atividades do módulo "Eu Me Comunico" (somente dados). Viram missões
 * no mapa pelo tradutor js/games/world/quest/adapters/communication.js.
 *
 * Cuidados pedagógicos refletidos no conteúdo:
 * - Fala, cartões, gestos e imagens são formas igualmente válidas de se comunicar.
 * - Dizer "não" ou "agora não" é sempre aceito e respeitado por quem responde.
 * - Escolhas pessoais não têm resposta certa. Só volta o cartão que não combina
 *   com a situação, com uma explicação calma.
 * - Noa é uma personagem de gênero neutro: evite "cansado/a", "obrigado/a".
 *
 * Campos comuns: id, type, part, title, instruction, greeting, success; listener
 * (quem escuta), quando houver.
 *
 * Tipos de atividade:
 *   talkCard  levar um cartão até quem escuta; a pessoa responde.
 *             options: [{ card, fit: likely|possible|unlikely, reply | message }]
 *   sentence  montar uma frase com peças.
 *             lines: [[{ text } | { slot, label }]],
 *             pieces: [{ card, group (= slot), reply? }], reply: modelo com {slot}
 *   dialogue  conversa em turnos; cada cartão escolhido muda a resposta.
 *             turns: [{ say, options: [{ card, fit, reply | message }] }]
 *   match     levar cada cartão até a situação em que ele ajuda.
 *             situations: [{ id, label, image }], items: [{ card, situation, hint }]
 *
 * Nunca mude o id de uma atividade publicada: o progresso salvo depende dele.
 */

import { homeAndSchool } from './homeAndSchool.js';
import { playAndFeelings } from './playAndFeelings.js';

export const activities = Object.freeze([...homeAndSchool, ...playAndFeelings]);
