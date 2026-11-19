# BRIEF u00F: Greater Elemental Of Fire (Elemental)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `wraith`; ataque `punch+dual_chop`; nota: big molten rock fists, horned skull, flame tail instead of legs
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 3] Rosto em caveira creme com chifres creme (ícone) no lugar do rosto e chifres pretos  
  Veredito: manter: laranja/vermelho grande; rosto creme ok
- [S, impacto 1] Punhos de rocha derretida 1,3x, escuros com fendas amarelas  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): caveira creme com dois chifres creme abertos, sob coroa de fogo amarela; punhos de rocha escura com fendas amarelas
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): laranja fundo no corpo de lava / rocha carvão-vinho nas ombreiras, braços e punhos / creme na caveira e nos chifres; acento amarelo vivo na coroa de fogo. Sem vermelho em área grande; mais escuro e mais rochoso que o h02Z
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família wraith); braços de rocha pendem ao lado com punhos enormes à frente; caveira olha a frente, coroa de fogo varrida para trás
- Locomoção visível (pernas, rodas, asas): sem pernas (wraith): cauda de lava em trombeta sobre placas de rocha

## Pedido do usuário (2026-11-19, refazer)
Vale sobre o resto deste brief (peça de identidade, paleta e pose antigas ficam sem efeito).

Pedido literal: "Fire elementals and Water elementals: the model must read as a LIQUID/FLOWING body, not a solid golem. Water: a rising wave/column of water with curling crest 'shoulders', arms as flowing streams ending in splashes, teardrop/wave wedge shapes, lighter foam caps on top, darker base pooling on the ground, drips; no hard armour blocks. Fire: flowing flame body — tongues of fire as tapered curved wedges rising and bending, molten core bright yellow → orange → deep red at the tips, lava drips running down and pooling at the base; silhouette of licking flames, not a block. Avoid full blue/red team-colour confusion (water toward teal/aqua + white foam; fire toward yellow-orange core), keep them distinct from each other by tier (greater = taller, more tongues/crest). Idle/walk: add a gentle procedural sway if the rig allows (existing clips otherwise)."

Esclarecimentos do coordenador:
- "Greater = mais alto" vale dentro da altura de unidade atual (UNIT_HEIGHT não muda): a hierarquia vem de proporção, mais cristas/línguas e silhueta.
- Sway só pelo script da unidade (pesos de osso); sem mexer em rig_motions nem em ferramenta compartilhada.
- Base empoçada/lava pequena e escura, sem virar disco: o disco de time fica visível em volta.
- Mãos nuas: se o `punch` regredir, `hand="L:-;R:-"`.

### Preenchido pelo builder (refazer)
- Peça de identidade: fogueira grande: miolo amarelo alto cercado por uma coroa de MUITAS línguas de fogo afiladas e curvas (mais línguas e mais altas que o h02Z), varridas para trás
- Paleta: amarelo vivo no miolo / laranja fundo nas línguas / vermelho profundo nas pontas; gotas de lava e base pequena vinho-carvão; acento = miolo amarelo e pontas amarelo-claras das línguas internas. Mais laranja e escuro que o h02Z; sem rocha, sem caveira creme
- Pose: sem papel (idle/walk da família wraith); sem rocha nem placas; os braços são duas línguas de fogo grossas que saem do miolo, arqueiam para a frente e terminam em punho de chama amarela; dois olhos escuros no miolo marcam a frente
- Locomoção visível: sem pernas: a chama afina até uma poça de lava pequena e escura, com gotas de lava escorrendo pelo corpo
