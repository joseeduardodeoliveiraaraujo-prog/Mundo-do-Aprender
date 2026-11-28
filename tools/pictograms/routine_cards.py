"""
Pictogramas dos cartões da rotina (assets/images/routine/<nome>.svg).

Cada cartão mostra o Noa fazendo a ação (dormir, escovar os dentes...) ou os
objetos da ação, com formas simples, cores da paleta do app e uma borda fina
em tom escuro de cada cor, para o desenho continuar legível em tamanho pequeno
(o quadro da rotina mostra o pictograma com 80 px). Sem texto dentro da imagem.

Uso: python tools/pictograms/routine_cards.py   (reescreve os SVGs)
"""

from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / 'assets' / 'images' / 'routine'

from pictokit import *  # noqa: F401,F403  (paleta, svg, head, body, stars, mãos)


CARDS = {
    # Dormir: Noa deitado na cama, de olhos fechados, com a lua e estrelas.
    'sleep': svg(
        f'<path d="M58 12a11 11 0 1 0 10 16a9 9 0 0 1 -10 -16z" fill="{YELLOW}" stroke="{YELLOW_D}" {LINE}/>',
        stars((22, 18), (40, 12)),
        f'<rect x="10" y="30" width="7" height="34" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<rect x="64" y="44" width="6" height="20" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<rect x="15" y="46" width="51" height="10" rx="2" fill="{WHITE}" stroke="{WHITE_D}" {LINE}/>',
        f'<rect x="17" y="38" width="16" height="9" rx="4" fill="{WHITE}" stroke="{WHITE_D}" {LINE}/>',
        head(27, 36, 8, eyes='closed', mouth='smile'),
        f'<path d="M30 46q2 -8 10 -8h20q6 0 6 6v4z" fill="{BLUE}" stroke="{BLUE_D}" {LINE}/>',
        f'<path d="M40 41v6M50 40v7" stroke="{BLUE_D}" stroke-width="1.5" stroke-linecap="round" opacity="0.6"/>',
    ),
    # Acordar: Noa sentado na cama, braços para cima, sol na janela.
    'wake-up': svg(
        f'<rect x="44" y="12" width="24" height="20" rx="2" fill="#fff1c9" stroke="{WOOD_D}" {LINE}/>',
        f'<circle cx="56" cy="28" r="6" fill="{YELLOW}"/>',
        f'<path d="M56 12v20M44 22h24" stroke="{WOOD_D}" stroke-width="2"/>',
        f'<rect x="10" y="36" width="7" height="28" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M20 34l-4 -10M36 34l4 -10" stroke="{SKIN}" stroke-width="5" stroke-linecap="round"/>',
        body(28, 34, 18, 16),
        head(28, 28, 8.5, eyes='open', mouth='smile'),
        f'<rect x="15" y="48" width="55" height="10" rx="2" fill="{WHITE}" stroke="{WHITE_D}" {LINE}/>',
        f'<path d="M15 50q20 -6 52 -2v8H15z" fill="{BLUE}" stroke="{BLUE_D}" {LINE}/>',
        f'<rect x="64" y="56" width="5" height="9" fill="{WOOD_D}"/>',
    ),
    # Fazer a higiene: Noa lavando o rosto na pia.
    'wash': svg(
        head(40, 26, 11, eyes='closed', mouth='smile'),
        f'<path d="M26 40q-2 -8 4 -12M54 40q2 -8 -4 -12" stroke="{SKIN}" stroke-width="5" stroke-linecap="round" fill="none"/>',
        f'<path d="M33 22q-1 3 0 4M47 22q1 3 0 4M40 34q-1 3 0 4" stroke="{WATER}" stroke-width="2" stroke-linecap="round"/>',
        f'<path d="M14 46h52q-2 16 -26 16t-26 -16z" fill="{WHITE}" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M56 46v-7h6" fill="none" stroke="{SHIRT_D}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<path d="M24 50q16 6 32 0" fill="none" stroke="{WATER}" stroke-width="3" stroke-linecap="round"/>',
        f'<rect x="36" y="62" width="8" height="8" fill="{WHITE_D}"/>',
    ),
    # Escovar os dentes: só a escova, grande, com pasta nas cerdas.
    'toothbrush': svg(
        '<g transform="translate(-3 0) rotate(-35 40 40)">'
        f'<rect x="8" y="40" width="44" height="9" rx="4.5" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>'
        f'<rect x="14" y="42.5" width="16" height="4" rx="2" fill="#f6b8aa"/>'
        f'<path d="M50 41h6q3 0 4 2h12v4h-12q-1 2 -4 2h-6z" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>'
        f'<rect x="52" y="30" width="19" height="11" rx="1.5" fill="{WHITE}" stroke="{SHIRT_D}" {LINE}/>'
        f'<path d="M55 31v9M59 31v9M63 31v9M67 31v9" stroke="{SHIRT}" stroke-width="1.5"/>'
        f'<path d="M50 30q2 -6 8 -5q3 -5 8 -2q6 -1 6 5q-10 3 -22 2z" fill="{SHIRT}" stroke="{SHIRT_D}" {LINE}/>'
        f'<path d="M56 26q4 -1 8 0" fill="none" stroke="{WHITE}" stroke-width="1.5" stroke-linecap="round"/>'
        '</g>',
    ),
    # Tomar banho: chuveiro, água caindo e espuma no cabelo do Noa.
    'shower': svg(
        f'<path d="M20 70V14h22v6" fill="none" stroke="{SHIRT_D}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<path d="M33 20h18l-3 6H36z" fill="{SHIRT}" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M37 30l-1 4M42 30v4M47 30l1 4" stroke="{WATER}" stroke-width="2.5" stroke-linecap="round"/>',
        body(44, 60, 22, 14, SKIN, SKIN_D),
        head(44, 48, 12, eyes='closed', mouth='smile'),
        f'<circle cx="38" cy="37" r="4" fill="{WHITE}" stroke="{WHITE_D}" stroke-width="1.2"/><circle cx="45" cy="35" r="5" fill="{WHITE}" stroke="{WHITE_D}" stroke-width="1.2"/><circle cx="52" cy="38" r="3.5" fill="{WHITE}" stroke="{WHITE_D}" stroke-width="1.2"/>',
        f'<path d="M28 50l-1 4M62 48l1 4M60 60l1 4" stroke="{WATER}" stroke-width="2.5" stroke-linecap="round"/>',
    ),
    # Tomar café: xícara de leite, pão e uma fruta na mesa.
    'breakfast': svg(
        f'<path d="M20 22q-3 4 0 8M27 20q-3 4 0 8" fill="none" stroke="{WHITE_D}" stroke-width="2" stroke-linecap="round"/>',
        f'<rect x="8" y="56" width="64" height="6" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M14 34h20v16q0 6 -6 6h-8q-6 0 -6 -6z" fill="{WHITE}" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M34 38h3a5 5 0 0 1 0 10h-3" fill="none" stroke="{SHIRT_D}" stroke-width="2.5"/>',
        f'<path d="M15 38h18" stroke="{SHIRT}" stroke-width="3"/>',
        f'<ellipse cx="54" cy="54" rx="15" ry="3" fill="{WHITE}" stroke="{WHITE_D}" {LINE}/>',
        f'<path d="M44 52v-10q0 -6 7 -6h6q7 0 7 6v10z" fill="#e9b872" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M47 50v-7q0 -4 5 -4h4q5 0 5 4v7z" fill="#fbe3b0"/>',
        f'<circle cx="60" cy="27" r="7" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/><path d="M60 20q1 -4 4 -5" stroke="{GREEN_D}" stroke-width="2" fill="none" stroke-linecap="round"/>',
    ),
    # Escolher a roupa: camiseta no cabide e calça dobrada.
    'clothes': svg(
        f'<path d="M34 16a4 4 0 1 1 6 3v3" fill="none" stroke="{WHITE_D}" stroke-width="2" stroke-linecap="round"/>',
        f'<path d="M40 22l-18 8" stroke="{WHITE_D}" stroke-width="2" stroke-linecap="round"/><path d="M40 22l18 8" stroke="{WHITE_D}" stroke-width="2" stroke-linecap="round"/>',
        f'<path d="M30 26l-14 8 5 9 6 -3v22h26V40l6 3 5 -9 -14 -8q-4 5 -10 5t-10 -5z" fill="{GREEN}" stroke="{GREEN_D}" {LINE}/>',
        f'<path d="M34 26q6 6 12 0" fill="none" stroke="{GREEN_D}" stroke-width="2"/>',
        f'<circle cx="40" cy="46" r="4" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.5"/>',
    ),
    # Ir à escola: prédio da escola com sino, porta e janelas.
    'school': svg(
        f'<rect x="34" y="16" width="12" height="10" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>',
        f'<path d="M37 26v-4a3 3 0 0 1 6 0v4z" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.5"/>',
        f'<path d="M10 40l30 -16 30 16z" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>',
        f'<rect x="14" y="40" width="52" height="26" fill="{YELLOW}" stroke="{YELLOW_D}" {LINE}/>',
        f'<rect x="34" y="50" width="12" height="16" rx="1" fill="{SHIRT_D}"/><circle cx="43" cy="58" r="1" fill="{YELLOW}"/>',
        f'<rect x="19" y="45" width="10" height="9" fill="{WHITE}" stroke="{SHIRT_D}" stroke-width="1.5"/><path d="M24 45v9M19 49.5h10" stroke="{SHIRT_D}" stroke-width="1"/>',
        f'<rect x="51" y="45" width="10" height="9" fill="{WHITE}" stroke="{SHIRT_D}" stroke-width="1.5"/><path d="M56 45v9M51 49.5h10" stroke="{SHIRT_D}" stroke-width="1"/>',
        f'<circle cx="40" cy="34" r="3.5" fill="{WHITE}" stroke="{CORAL_D}" stroke-width="1.5"/>',
        f'<path d="M6 66h68" stroke="{GREEN_D}" stroke-width="3" stroke-linecap="round"/>',
    ),
    # Organizar os materiais: livros empilhados, estojo e lápis.
    'materials': svg(
        f'<rect x="12" y="54" width="36" height="9" rx="2" fill="{PURPLE}" stroke="{PURPLE_D}" {LINE}/>',
        f'<rect x="15" y="45" width="32" height="9" rx="2" fill="{SHIRT}" stroke="{SHIRT_D}" {LINE}/>',
        f'<rect x="13" y="36" width="34" height="9" rx="2" fill="{GREEN}" stroke="{GREEN_D}" {LINE}/>',
        f'<path d="M17 58.5h26M19 49.5h24M17 40.5h26" stroke="{WHITE}" stroke-width="1.5" opacity="0.8"/>',
        f'<rect x="50" y="44" width="20" height="19" rx="5" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/><path d="M50 50h20" stroke="{CORAL_D}" stroke-width="1.5"/>',
        f'<g transform="rotate(-30 40 24)"><rect x="26" y="20" width="28" height="6" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.5"/><path d="M54 20l6 3 -6 3z" fill="#f3d9b0" stroke="{YELLOW_D}" stroke-width="1.5" stroke-linejoin="round"/><rect x="22" y="20" width="4" height="6" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1.5"/></g>',
    ),
    # Fazer a tarefa da escola: Noa escrevendo no caderno aberto, na mesa.
    'homework': svg(
        body(40, 36, 26, 18),
        head(40, 24, 10, eyes='open', mouth='smile'),
        f'<rect x="6" y="52" width="68" height="8" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M16 54l3 -14h20l1 14zM40 54l1 -14h20l3 14z" fill="{WHITE}" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M21 45h15M20 49h16M44 45h14M44 49h10" stroke="{SHIRT}" stroke-width="1.6" stroke-linecap="round"/>',
        f'<g transform="rotate(30 58 46)"><rect x="56" y="30" width="5" height="16" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.5"/><path d="M56 46l2.5 5 2.5 -5z" fill="#f3d9b0" stroke="{YELLOW_D}" stroke-width="1.2"/></g>',
        f'<circle cx="56" cy="47" r="3.5" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>',
    ),
    # Descansar: Noa sentado no sofá, relaxado, de olhos fechados.
    'rest': svg(
        f'<rect x="10" y="30" width="60" height="20" rx="6" fill="{GREEN}" stroke="{GREEN_D}" {LINE}/>',
        body(40, 40, 20, 14),
        head(40, 32, 10, eyes='closed', mouth='smile'),
        f'<rect x="8" y="46" width="64" height="12" rx="5" fill="#b5d9a3" stroke="{GREEN_D}" {LINE}/>',
        f'<rect x="6" y="40" width="10" height="18" rx="4" fill="{GREEN}" stroke="{GREEN_D}" {LINE}/><rect x="64" y="40" width="10" height="18" rx="4" fill="{GREEN}" stroke="{GREEN_D}" {LINE}/>',
        f'<rect x="12" y="58" width="4" height="6" fill="{GREEN_D}"/><rect x="64" y="58" width="4" height="6" fill="{GREEN_D}"/>',
        f'<rect x="18" y="36" width="12" height="10" rx="3" fill="{YELLOW}" stroke="{YELLOW_D}" {LINE}/>',
    ),
    # Brincar: Noa feliz segurando a bola, com blocos de brinquedo.
    'play': svg(
        body(32, 44, 22, 22),
        head(32, 32, 11, eyes='open', mouth='smile'),
        f'<circle cx="56" cy="38" r="12" fill="{YELLOW}" stroke="{YELLOW_D}" {LINE}/>',
        f'<path d="M44 38h24M56 26q-7 12 0 24M56 26q7 12 0 24" fill="none" stroke="{YELLOW_D}" stroke-width="1.8"/>',
        f'<circle cx="45" cy="44" r="3.5" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1.5"/>',
        f'<rect x="50" y="56" width="10" height="10" rx="1.5" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/><rect x="60" y="56" width="10" height="10" rx="1.5" fill="{SHIRT}" stroke="{SHIRT_D}" {LINE}/><rect x="55" y="46" width="10" height="10" rx="1.5" fill="{GREEN}" stroke="{GREEN_D}" {LINE}/>',
    ),
    # Arrumar o quarto: guardar o urso e os blocos na caixa de brinquedos.
    'tidy': svg(
        f'<path d="M12 44h56v18q0 4 -4 4H16q-4 0 -4 -4z" fill="{PURPLE}" stroke="{PURPLE_D}" {LINE}/>',
        f'<rect x="10" y="40" width="60" height="7" rx="2" fill="{PURPLE}" stroke="{PURPLE_D}" {LINE}/>',
        f'<rect x="32" y="52" width="16" height="6" rx="3" fill="{PURPLE_D}" opacity="0.5"/>',
        f'<circle cx="27" cy="30" r="8" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/><circle cx="21" cy="23" r="3.5" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/><circle cx="33" cy="23" r="3.5" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<circle cx="24.5" cy="29" r="1.2" fill="{INK}"/><circle cx="29.5" cy="29" r="1.2" fill="{INK}"/><ellipse cx="27" cy="33" rx="3" ry="2" fill="#f3d9b0"/>',
        f'<rect x="44" y="28" width="11" height="11" rx="1.5" fill="{SHIRT}" stroke="{SHIRT_D}" {LINE}/><rect x="55" y="22" width="10" height="10" rx="1.5" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>',
        f'<path d="M50 12v9M46 17l4 4 4 -4" fill="none" stroke="{SHIRT_D}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
    # Preparar a mochila para amanhã: mochila aberta com caderno e lápis entrando.
    'backpack': svg(
        f'<rect x="18" y="16" width="16" height="22" rx="2" fill="{GREEN}" stroke="{GREEN_D}" {LINE} transform="rotate(-10 26 27)"/>',
        f'<rect x="44" y="12" width="5" height="22" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.5" transform="rotate(12 46 23)"/>',
        f'<path d="M24 32v-3a3 3 0 0 1 3 -3M56 32v-3a3 3 0 0 0 -3 -3" fill="none" stroke="{SHIRT_D}" stroke-width="3"/>',
        f'<rect x="16" y="28" width="48" height="40" rx="12" fill="{SHIRT}" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M18 36h44" stroke="{SHIRT_D}" stroke-width="2"/>',
        f'<rect x="24" y="46" width="32" height="16" rx="5" fill="#5aa7c2" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M30 51h20" stroke="{SHIRT_D}" stroke-width="1.5"/><circle cx="40" cy="51" r="1.8" fill="{YELLOW}"/>',
    ),
    # Me ajuda?: Noa levanta a mão e pergunta a um adulto (balão com "?").
    'ask': svg(
        f'<path d="M58 64v-10q0 -8 -10 -8h-0q-10 0 -10 8v10z" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>',
        adult_head(52, 34),
        body(24, 52, 18, 14),
        f'<path d="M16 56l-4 -14" stroke="{SKIN}" stroke-width="5" stroke-linecap="round"/>',
        open_hand(12, 40, 0.55),
        head(24, 44, 8.5),
        f'<path d="M22 8h22q5 0 5 5v8q0 5 -5 5h-10l-6 6v-6h-6q-5 0 -5 -5v-8q0 -5 5 -5z" fill="{WHITE}" stroke="{SHIRT_D}" {LINE}/>',
        question_mark(33, 17, SHIRT_D, 1.1),
    ),
    # Depois: ampulheta com areia caindo (esperar um pouco).
    'hourglass': svg(
        f'<rect x="22" y="12" width="36" height="7" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<rect x="22" y="61" width="36" height="7" rx="2" fill="{WOOD}" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M27 19q0 15 11 21q-11 6 -11 21h26q0 -15 -11 -21q11 -6 11 -21z" fill="#f4fbfd" stroke="{SHIRT_D}" {LINE}/>',
        f'<path d="M32 26h16q-2 6 -8 10q-6 -4 -8 -10z" fill="{YELLOW}"/>',
        f'<path d="M40 38v18" stroke="{YELLOW}" stroke-width="1.6"/>',
        f'<path d="M30 60q2 -9 10 -10q8 1 10 10z" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.2"/>',
        f'<path d="M31 22q1 6 5 10" fill="none" stroke="{WHITE}" stroke-width="2" stroke-linecap="round"/>',
    ),
    # Lanche: maçã, sanduíche e caixinha de suco.
    'snack': svg(
        f'<path d="M12 56h56" stroke="{WOOD_D}" stroke-width="2.5" stroke-linecap="round"/>',
        f'<rect x="50" y="26" width="16" height="29" rx="2" fill="{YELLOW}" stroke="{YELLOW_D}" {LINE}/>',
        f'<path d="M54 26v-8l6 -3" fill="none" stroke="{WHITE_D}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<circle cx="58" cy="42" r="4.5" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1.5"/>',
        f'<path d="M14 48q0 -10 14 -10t14 10z" fill="#e9b872" stroke="{WOOD_D}" {LINE}/>',
        f'<path d="M14 49q4 -3 7 0t7 0t7 0t7 0" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round"/>',
        f'<rect x="15" y="50" width="26" height="5" rx="2" fill="#e9b872" stroke="{WOOD_D}" {LINE}/>',
        f'<circle cx="30" cy="26" r="8" fill="{CORAL}" stroke="{CORAL_D}" {LINE}/>',
        f'<path d="M30 18q1 -4 4 -5" fill="none" stroke="{WOOD_D}" stroke-width="2" stroke-linecap="round"/><path d="M31 17q4 -4 8 -1q-4 3 -8 1z" fill="{GREEN}" stroke="{GREEN_D}" stroke-width="1.2"/>',
        f'<path d="M26 22q-2 2 -1 5" fill="none" stroke="#f8c4b8" stroke-width="2" stroke-linecap="round"/>',
    ),
}


def main():
    for name, content in CARDS.items():
        (OUT / f'{name}.svg').write_text(content, encoding='utf-8', newline='\n')
    print(f'{len(CARDS)} pictogramas em {OUT}')


if __name__ == '__main__':
    main()
