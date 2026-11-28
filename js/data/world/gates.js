/**
 * Quebra-cabeças que abrem caminhos fechados (somente dados): id do `gate` de um lugar
 * no mapa → quebra-cabeça. Lógica: js/games/world/gates.js e gateQuest.js.
 *
 * Dois tipos:
 *   cena de perto  { intro, success, goal, closeup, tasks, choose }  (ex.: ./closeups/bridge.js); `choose`
 *                  dá botões "escolher e pôr" que não entregam a resposta (js/games/world/closeup/closeupChoice.js)
 *   achar e levar  { kind: 'carry', intro, success, goal, near (id do lugar perto de onde os
 *                  objetos aparecem), items: [{ id, label, art, ok, reply }], emptyHint }
 *                  a criança acha o objeto certo no mapa e leva até o caminho fechado
 */

import { bridgeGate } from './closeups/bridge.js';
import { zooGate } from './closeups/zooLock.js';

/** Porteira da fazendinha: o Zé perdeu a chave perto do banco da praça. */
const farmGate = Object.freeze({
  kind: 'carry',
  intro: 'A porteira da fazendinha está trancada. Tem um bilhete do Zé: "Perdi a chave perto do banco da praça." Vamos procurar?',
  success: 'A porteira abriu! Agora dá para entrar na fazendinha.',
  goal: 'Ache a chave perto do banco da praça e leve até a porteira.',
  near: 'hood-bench',
  // A chave vem por último: os botões "Pegar" seguem esta ordem e não entregam a resposta.
  items: [
    { id: 'rock', label: 'Pedra', art: 'rock', ok: false, reply: 'Isto é uma pedra. Pedra não abre cadeado. Vamos procurar a chave?' },
    { id: 'leaf', label: 'Folha', art: 'leaves', ok: false, reply: 'Isto é uma folha. Folha não abre cadeado. Vamos procurar a chave?' },
    { id: 'key', label: 'Chave', art: 'key', ok: true, reply: 'A chave! Ela abre o cadeado da porteira.' },
  ],
  emptyHint: 'A porteira precisa da chave. A chave está perto do banco da praça.',
});

export const gatePuzzles = Object.freeze({ bridge: bridgeGate, zoo: zooGate, farm: farmGate });
