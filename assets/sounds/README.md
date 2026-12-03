# assets/sounds

Sons e narrações das atividades.

- Organize em subpastas por módulo: `emotions/`, `routine/`, `animals/`, `communication/`.
- `effects/`: efeitos do jogo (escolher, pegar, pôr, achar, estrela, caminho aberto, porta), criados pelo
  projeto em `tools/audio/make_effects.py` (sem licença de terceiros). Tocados por `js/soundEffects.js`.
- Nomes em minúsculas, sem acentos e com hífen: `som-cachorro.mp3`.
- Formato `.wav` mono 22 050 Hz (todos os navegadores atuais tocam; leve para sons curtos) ou `.mp3`; curtos e com volume normalizado.
- Sons suaves: sem ruídos altos, agudos ou súbitos.
- Nenhum som toca automaticamente; respeite sempre a preferência "Sons ligados" (`soundEnabled`).
- Registre a origem e a licença de sons de terceiros em `CREDITS.md` nesta pasta.
