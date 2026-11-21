# BRIEF h02X: Elemental Of Water (Elemental)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `wraith`; ataque `punch+dual_chop`; nota: muscular water torso with big fists, no blade or fin
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 3] Punhos fechados 1,4x e crista de espuma branca 1,3x curvando à frente por cima do peito (ícone); corpo ciano-claro dessaturado  
  Veredito: manter, sobe: idem; dessaturar e crista de espuma branca (o branco lê)

## Par confundível
| `h02W` ~ `h02X` ~ `h02Y` | iguais (ciano), somem no disco azul | três valores: teal claro, ciano dessaturado com espuma branca, azul-esverdeado escuro com poça |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): crista de espuma branca grande (topo, dois lobos e rolo caindo à frente sobre o peito) e dois punhos fechados enormes e escuros
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ciano dessaturado médio no tronco / petróleo escuro nos punhos e no pé / espuma quase branca no topo; acento aqua saturado nas braçadeiras dos punhos e no lombo da onda. Valor médio entre h02W (claro) e h02Y (escuro)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família wraith); braços de gorila pendem ao lado com os punhos fechados à frente dos quadris; crista quebra à frente
- Locomoção visível (pernas, rodas, asas): sem pernas (wraith): pé d'água escuro em trombeta; sem espelho d'água no chão

## Pedido do usuário (2026-11-19, refazer)
Vale sobre o resto deste brief (peça de identidade, paleta e pose antigas ficam sem efeito).

Pedido literal: "Fire elementals and Water elementals: the model must read as a LIQUID/FLOWING body, not a solid golem. Water: a rising wave/column of water with curling crest 'shoulders', arms as flowing streams ending in splashes, teardrop/wave wedge shapes, lighter foam caps on top, darker base pooling on the ground, drips; no hard armour blocks. Fire: flowing flame body — tongues of fire as tapered curved wedges rising and bending, molten core bright yellow → orange → deep red at the tips, lava drips running down and pooling at the base; silhouette of licking flames, not a block. Avoid full blue/red team-colour confusion (water toward teal/aqua + white foam; fire toward yellow-orange core), keep them distinct from each other by tier (greater = taller, more tongues/crest). Idle/walk: add a gentle procedural sway if the rig allows (existing clips otherwise)."

Esclarecimentos do coordenador:
- "Greater = mais alto" vale dentro da altura de unidade atual (UNIT_HEIGHT não muda): a hierarquia vem de proporção, mais cristas/línguas e silhueta.
- Sway só pelo script da unidade (pesos de osso); sem mexer em rig_motions nem em ferramenta compartilhada.
- Base empoçada/lava pequena e escura, sem virar disco: o disco de time fica visível em volta.
- Mãos nuas: se o `punch` regredir, `hand="L:-;R:-"`.

### Preenchido pelo builder (refazer)
- Peça de identidade: coluna d'água com DUAS cristas de ombro enroladas (uma em cada lado, cada uma com capa de espuma branca) em volta de uma crista central que quebra à frente
- Paleta: aqua/ciano-esverdeado médio no corpo / teal mais escuro nos jatos dos braços / base petróleo-esverdeada escura e pequena; espuma quase branca nas três capas; acento aqua vivo no lombo. Valor médio entre h02W (claro) e h02Y (escuro)
- Pose: sem papel (idle/walk da família wraith); corpo de água sem tronco musculoso, sem armadura; os braços são dois jatos d'água que descem das cristas de ombro, arqueiam para a frente e terminam em respingo aberto e claro
- Locomoção visível: sem pernas: coluna d'água sobre uma poça pequena e escura, com rabicho para trás e gotas pingando das cristas
