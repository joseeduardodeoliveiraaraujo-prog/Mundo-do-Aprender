/**
 * Menu do jogo ao lado do mapa: três botões grandes com desenho (Agenda, Álbum, Ir até),
 * cada um abrindo sua janela. Os botões mostram o progresso (ex.: "2/21"), então a criança
 * vê quanto já fez sem abrir nada. Ver gamePanel.js, dayAgenda.js, stickerAlbum.js e
 * placesList.js.
 */

import { el } from '../../components/dom.js';
import { fillTemplate } from '../../components/text.js';
import { createGamePanel } from './gamePanel.js';
import { createDayAgenda } from './dayAgenda.js';
import { createStickerAlbum } from './stickerAlbum.js';
import { createPlacesList } from './placesList.js';

/**
 * @param {{ data: Object, world: Object, texts: Object }} options  data = worldData; texts = worldData.texts
 * @returns {{ element: HTMLElement, dialogs: HTMLDialogElement[], refresh: () => void,
 *   showPlaces: (map: Object) => void, close: () => void }}
 */
export function createWorldMenu({ data, world, texts }) {
  const { menuTiles: tiles } = texts;
  const agenda = createDayAgenda({ data, texts: texts.agenda });
  const album = createStickerAlbum({ data, texts: texts.album });
  const places = createPlacesList({ texts, world, onGo: () => placesPanel.close() });

  const panel = (id, art, content, className) => createGamePanel({
    id, art, content, className, label: tiles[id].label, title: tiles[id].title, closeLabel: tiles.close,
  });
  const agendaPanel = panel('agenda', 'wallClock', agenda.element);
  const albumPanel = panel('album', 'markDone', album.element, 'game-panel--wide');
  // `world__places`: a janela da lista de lugares (os testes em tools/test/ a abrem por essa classe).
  const placesPanel = panel('places', 'sign', places.element, 'world__places');
  const panels = [agendaPanel, albumPanel, placesPanel];

  /** Atualiza a agenda, o álbum e os contadores dos botões (depois de cada desafio ou figurinha). */
  function refresh() {
    [[agendaPanel, agenda], [albumPanel, album]].forEach(([target, source]) => {
      const { completed, total, summary } = source.refresh();
      target.setBadge(fillTemplate(tiles.badge, { completed, total }), summary);
    });
  }

  refresh();
  return {
    element: el('nav', { className: 'world__tiles', attrs: { 'aria-label': tiles.navLabel } }, panels.map((p) => p.tile)),
    dialogs: panels.map((p) => p.dialog),
    refresh,
    showPlaces: places.show,
    close: () => panels.forEach((p) => p.close()),
  };
}
