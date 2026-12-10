"""Grava o índice do atlas (js/data/world/atlas.js). Usado por build_atlas.py e add_pieces.py."""
import json


def write_index(project, frames, size):
    """`frames`: nome → [x, y, largura, altura]; `size`: (largura, altura) do atlas.png."""
    lines = ',\n'.join(f"  {json.dumps(n) if not n.isidentifier() else n}: [{', '.join(map(str, frames[n]))}]" for n in sorted(frames))
    js = f"""/**
 * Atlas de imagens do Bairro do Noa (somente dados): nome → [x, y, largura, altura]
 * em pixels dentro de assets/images/world/atlas.png.
 *
 * Gerado por script a partir de Sprout Lands (Cup Nooble), Ninja Adventure
 * (CC0) e peças próprias; origem e licenças em assets/images/world/CREDITS.md.
 * Não edite à mão: gere de novo o atlas.
 */

/** Tamanho de um bloco do mapa, em pixels. */
export const TILE_SIZE = 16;

export const ATLAS_SRC = 'assets/images/world/atlas.png';

/** Largura e altura de assets/images/world/atlas.png, em pixels. */
export const ATLAS_SIZE = Object.freeze([{size[0]}, {size[1]}]);

export const ATLAS_FRAMES = Object.freeze({{
{lines},
}});
"""
    open(f'{project}/js/data/world/atlas.js', 'w', encoding='utf-8').write(js)
