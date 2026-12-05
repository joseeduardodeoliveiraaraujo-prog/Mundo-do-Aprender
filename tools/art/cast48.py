"""Elenco dos cartões-vinheta 48×40: as cores de cada pessoa além do Noa.

O Noa usa os padrões de cardkit48.py (SKIN, HAIR, SHIRT). Os dicionários CAIO e
GABI vão direto para `side_figure(..., **GABI)` (profile48.py).
"""
from cardkit48 import ADULT_SKIN, ADULT_HAIR, CORAL

# Caio: amigo do Noa, cabelo curto escuro e camiseta laranja
CAIO_HAIR = ((60, 46, 50), (44, 34, 40), (86, 70, 74))
CAIO_SKIN = ((214, 160, 118), (186, 132, 96), (230, 184, 144))
CAIO_SHIRT = ((240, 180, 96), (214, 150, 70), (250, 206, 140))
CAIO = {'skin': CAIO_SKIN, 'hair': CAIO_HAIR, 'shirt': CAIO_SHIRT}

# Gabi: adulta que ajuda o Noa, com coque
GABI = {'skin': ADULT_SKIN, 'hair': ADULT_HAIR, 'shirt': CORAL, 'adult': True, 'bun': True}
