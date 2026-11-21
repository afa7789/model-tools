# BRIEF h02Y: Greater Elemental Of Water (Elemental)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `wraith`; ataque `chop_2h+spin_2h`; nota: both arms wave slam; illusion; topples in death
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 3] Poça circular clara 1,3x na base e crista mais alta; conchas laranja 1,2x  
  Veredito: manter, sobe: idem; azul-esverdeado escuro + poça
- [S, impacto 3] Corpo em azul-esverdeado mais escuro que os menores (valor separa os três)  
  Veredito: manter: corpo na cor do time confirmado sobre o disco

## Par confundível
| `h02W` ~ `h02X` ~ `h02Y` | iguais (ciano), somem no disco azul | três valores: teal claro, ciano dessaturado com espuma branca, azul-esverdeado escuro com poça |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): ombreiras marrons com conchas laranja grandes (uma por ombro, viradas para cima e para fora) sob uma crista de espuma alta
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): azul-esverdeado escuro (petróleo) no corpo / marrom nas ombreiras / poça clara verde-água na base e espuma clara (azul-gelo) no topo; acento laranja saturado nas conchas dos ombros. É o mais escuro dos três de água
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família wraith); braços gigantes pendem ao lado, punhos escuros; crista quebra à frente
- Locomoção visível (pernas, rodas, asas): sem pernas (wraith): pé d'água que abre numa poça circular clara

## Pedido do usuário (2026-11-19, refazer)
Vale sobre o resto deste brief (peça de identidade, paleta e pose antigas ficam sem efeito).

Pedido literal: "Fire elementals and Water elementals: the model must read as a LIQUID/FLOWING body, not a solid golem. Water: a rising wave/column of water with curling crest 'shoulders', arms as flowing streams ending in splashes, teardrop/wave wedge shapes, lighter foam caps on top, darker base pooling on the ground, drips; no hard armour blocks. Fire: flowing flame body — tongues of fire as tapered curved wedges rising and bending, molten core bright yellow → orange → deep red at the tips, lava drips running down and pooling at the base; silhouette of licking flames, not a block. Avoid full blue/red team-colour confusion (water toward teal/aqua + white foam; fire toward yellow-orange core), keep them distinct from each other by tier (greater = taller, more tongues/crest). Idle/walk: add a gentle procedural sway if the rig allows (existing clips otherwise)."

Esclarecimentos do coordenador:
- "Greater = mais alto" vale dentro da altura de unidade atual (UNIT_HEIGHT não muda): a hierarquia vem de proporção, mais cristas/línguas e silhueta.
- Sway só pelo script da unidade (pesos de osso); sem mexer em rig_motions nem em ferramenta compartilhada.
- Base empoçada/lava pequena e escura, sem virar disco: o disco de time fica visível em volta.
- Mãos nuas: se o `punch` regredir, `hand="L:-;R:-"`.

### Preenchido pelo builder (refazer)
- Peça de identidade: a onda grande: coluna d'água alta e esguia com crista central alta que quebra à frente, duas cristas de ombro enroladas e uma barbatana de onda atrás, todas com capa de espuma (o maior dos três: mais cristas e mais alto na proporção)
- Paleta: teal profundo (azul-esverdeado escuro) no corpo / teal médio nas cristas e nos jatos / base petróleo escura e pequena; espuma branca nas capas; acento aqua vivo no lombo das cristas. O mais escuro dos três de água; sem conchas nem ombreiras
- Pose: sem papel (idle/walk da família wraith); corpo de água, sem armadura; os braços são dois jatos d'água longos que descem das cristas de ombro, abrem para os lados e para a frente e terminam em respingo grande e claro
- Locomoção visível: sem pernas: coluna d'água sobre uma poça pequena e escura, com rabicho para trás e gotas pingando das cristas
