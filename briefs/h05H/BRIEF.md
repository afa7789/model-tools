# BRIEF h05H: Vampire Lord (Undead)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `dual_chop`; nota: large claws on both hands, horns, big bat wings on the back
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Asas de morcego 1,2x mais abertas com nervuras douradas e chifres 1,2x  
  Veredito: manter

## Par confundível
| `h01U` ~ `h05H` | iguais (roxo-preto) | `h01U` gola em leque de forro vinho; `h05H` asas abertas com nervura dourada |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): asas de morcego abertas 1,2x, varridas para trás e inclinadas (leem de perfil dos dois lados), membrana violeta com nervuras douradas de 0,26-0,30 m
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): roxo 0x4A2C6E (primário) / carvão-violeta da armadura / violeta 0x6A3A86 da membrana; cabelo lilás claro no topo; acento: dourado das nervuras e pontas dos chifres; garras creme; preto chapado trocado por carvão-violeta
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): stealth: os dois braços dobrados à frente, garras creme 1,5x adiante do corpo; o clipe inclina o tronco 12 graus; gola alta rebaixada (a gola em leque é do h01U)
- Locomoção visível (pernas, rodas, asas): pernas e botas com garras à vista sob o manto; asas
