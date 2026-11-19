# BRIEF h02W: Lesser Elemental Of Water (Elemental)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `wraith`; ataque `punch`; nota: wave base, splashing slap; topples in death
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 3] Só a onda: crista quebrando alta sem tronco musculoso, braços em clava longos; verde-água (teal) e sem anel de base  
  Veredito: manter, sobe: os três de água são o mesmo boneco ciano, sobre disco azul e sobre a praça azul: R15 confirmado na partida; teal + sem tronco

## Par confundível
| `h02W` ~ `h02X` ~ `h02Y` | iguais (ciano), somem no disco azul | três valores: teal claro, ciano dessaturado com espuma branca, azul-esverdeado escuro com poça |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): a crista da onda: fita verde-água que sobe e quebra à frente num rolo de espuma (o corpo é só a onda, sem tronco e sem anel de base)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): verde-água claro (mint) no corpo / teal saturado nas clavas e no pé / espuma quase branca no topo; acento esmeralda saturado no lombo do arco (três anéis). Separa do h02X por matiz (verde contra ciano-cinza) e peça; em valor os dois ficaram próximos, o h02Y é o escuro
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família wraith); dois braços em clava longos pendem ao lado e à frente, pontas quase no chão; a crista em balanço aponta a frente
- Locomoção visível (pernas, rodas, asas): sem pernas (wraith): pé d'água que desliza, com esteira afilada para trás (centra o corpo no disco); sem anel no chão

## Pedido do usuário (2026-11-19, refazer)
Vale sobre o resto deste brief (peça de identidade, paleta e pose antigas ficam sem efeito).

Pedido literal: "Fire elementals and Water elementals: the model must read as a LIQUID/FLOWING body, not a solid golem. Water: a rising wave/column of water with curling crest 'shoulders', arms as flowing streams ending in splashes, teardrop/wave wedge shapes, lighter foam caps on top, darker base pooling on the ground, drips; no hard armour blocks. Fire: flowing flame body — tongues of fire as tapered curved wedges rising and bending, molten core bright yellow → orange → deep red at the tips, lava drips running down and pooling at the base; silhouette of licking flames, not a block. Avoid full blue/red team-colour confusion (water toward teal/aqua + white foam; fire toward yellow-orange core), keep them distinct from each other by tier (greater = taller, more tongues/crest). Idle/walk: add a gentle procedural sway if the rig allows (existing clips otherwise)."

Esclarecimentos do coordenador:
- "Greater = mais alto" vale dentro da altura de unidade atual (UNIT_HEIGHT não muda): a hierarquia vem de proporção, mais cristas/línguas e silhueta.
- Sway só pelo script da unidade (pesos de osso); sem mexer em rig_motions nem em ferramenta compartilhada.
- Base empoçada/lava pequena e escura, sem virar disco: o disco de time fica visível em volta.
- Mãos nuas: se o `punch` regredir, `hand="L:-;R:-"`.

### Preenchido pelo builder (refazer)
- Peça de identidade: uma onda só: coluna d'água que sobe e quebra à frente numa crista única com capa de espuma clara (o menor dos três de água: uma crista, sem cristas de ombro)
- Paleta: verde-água claro (mint/teal claro) no corpo / teal médio nos jatos dos braços / base petróleo-esverdeada escura e pequena; espuma quase branca no topo; acento aqua saturado no lombo da onda. O mais claro dos três de água
- Pose: sem papel (idle/walk da família wraith); corpo de água sem tronco, sem armadura; os braços são dois jatos d'água curtos que saem dos lados da onda, arqueiam para a frente e terminam em respingo aberto e claro; a crista aponta a frente
- Locomoção visível: sem pernas: coluna d'água que desliza sobre uma poça pequena e escura, com rabicho afilado para trás e gotas pingando da crista
