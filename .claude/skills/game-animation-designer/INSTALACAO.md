# Game Animation Designer — instalação e uso

## Instalação

Extraia a pasta `game-animation-designer` para:

`.claude/skills/game-animation-designer/`

Estrutura:

```text
.claude/
└── skills/
    └── game-animation-designer/
        ├── SKILL.md
        └── references/
```

## Auditoria sem alterações

```text
Use a Skill game-animation-designer para auditar as animações atuais do jogo.
Não edite arquivos ainda. Inspecione personagens, spritesheets, atlas, tweens,
transições, feedbacks e ciclo de vida das cenas. Identifique oportunidades e riscos
para controles, colisões, acessibilidade e desempenho. Entregue um plano priorizado.
```

## Animar um personagem

```text
Use a Skill game-animation-designer para planejar e implementar animações para
[PERSONAGEM]. Primeiro descubra os sprites e frames disponíveis e como o personagem
é controlado. Proponha estados e transições (por exemplo idle, walk, interaction e
reaction), sem inventar frames inexistentes. Preserve controles, hitbox, colisões,
lógica e arquitetura. Valide o resultado e liste os arquivos alterados.
```

## Animar interface ou cenário

```text
Use a Skill game-animation-designer para adicionar movimento sutil e funcional a
[INTERFACE/CENÁRIO]. Priorize feedback claro, transições suaves e pixel art nítida.
Evite excesso de movimento. Respeite acessibilidade, movimento reduzido, desempenho
e interações existentes. Inspecione antes de editar e valide depois.
```

A Skill orienta o Claude Code; não cria automaticamente sprites. O Claude deve inspecionar os assets disponíveis e implementar apenas o que for sustentado pelos arquivos do projeto.
