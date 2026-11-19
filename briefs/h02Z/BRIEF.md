# BRIEF h02Z: Elemental Of Fire (Elemental)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `wraith`; ataque `throw`; nota: legless flame body pitches fireball; topples in death
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 2] Placas de crosta de basalto escuro nos ombros e nas costas (hoje laranja uniforme, sem blocos de valor); chama amarela da cabeça 2x  
  Veredito: manter: vermelho-laranja lê no time azul, some no disco vermelho: crosta de basalto escura resolve os dois
- [M, impacto 1] Barra do corpo em 4 a 5 gotas de lava escorrendo (ícone) no lugar do disco liso da base  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): chama amarela grande no topo da cabeça, varrida para trás, sobre capuz de lava com máscara escura de dois olhos claros
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): âmbar/amarelo-alaranjado claro no corpo / crosta de basalto carvão-vinho nos ombros e nas costas / laranja fundo nas gotas da barra; acento amarelo vivo na chama do topo. Sem vermelho em área grande; mais claro e amarelo que o u00F
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família wraith); braços grossos pendem ao lado, punhos de lava; rosto escuro à frente, chama varrida para trás
- Locomoção visível (pernas, rodas, asas): sem pernas (wraith): manto de lava que escorre em 5 gotas na barra, sem disco liso

## Pedido do usuário (2026-11-19, refazer)
Vale sobre o resto deste brief (peça de identidade, paleta e pose antigas ficam sem efeito).

Pedido literal: "Fire elementals and Water elementals: the model must read as a LIQUID/FLOWING body, not a solid golem. Water: a rising wave/column of water with curling crest 'shoulders', arms as flowing streams ending in splashes, teardrop/wave wedge shapes, lighter foam caps on top, darker base pooling on the ground, drips; no hard armour blocks. Fire: flowing flame body — tongues of fire as tapered curved wedges rising and bending, molten core bright yellow → orange → deep red at the tips, lava drips running down and pooling at the base; silhouette of licking flames, not a block. Avoid full blue/red team-colour confusion (water toward teal/aqua + white foam; fire toward yellow-orange core), keep them distinct from each other by tier (greater = taller, more tongues/crest). Idle/walk: add a gentle procedural sway if the rig allows (existing clips otherwise)."

Esclarecimentos do coordenador:
- "Greater = mais alto" vale dentro da altura de unidade atual (UNIT_HEIGHT não muda): a hierarquia vem de proporção, mais cristas/línguas e silhueta.
- Sway só pelo script da unidade (pesos de osso); sem mexer em rig_motions nem em ferramenta compartilhada.
- Base empoçada/lava pequena e escura, sem virar disco: o disco de time fica visível em volta.
- Mãos nuas: se o `punch` regredir, `hand="L:-;R:-"`.

### Preenchido pelo builder (refazer)
- Peça de identidade: corpo de chama: miolo amarelo vivo em gota de onde sobem línguas de fogo afiladas e curvas (uma central e poucas em volta), varridas para trás
- Paleta: amarelo vivo no miolo / laranja nas línguas / vermelho profundo só nas pontas das línguas; gotas de lava laranja-escuro e base pequena vinho-carvão; acento = o próprio miolo amarelo no alto. Mais claro e amarelo que o u00F
- Pose: sem papel (idle/walk da família wraith); sem rocha, sem placas, sem máscara; os braços são duas línguas de fogo que saem do miolo, arqueiam para a frente e terminam em chama aberta amarela; dois olhos escuros pequenos no miolo marcam a frente
- Locomoção visível: sem pernas: a chama afina até uma poça de lava pequena e escura, com gotas de lava escorrendo pelo corpo
