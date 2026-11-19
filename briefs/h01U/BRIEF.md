# BRIEF h01U: Vampire (Undead)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+dual_slice`; nota: bare long-fingered claws on both hands, hooded purple coat; NO wings on the model
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Gola alta em leque atrás da cabeça, forro vinho (os ícones dos dois vampiros mostram gola pontuda grande)  
  Veredito: manter
- [M, impacto 2] Garras 1,5x em creme, mãos à frente do corpo (idle furtivo)  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `h01U` ~ `h05H` | iguais (roxo-preto) | `h01U` gola em leque de forro vinho; `h05H` asas abertas com nervura dourada |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): gola alta em leque atrás da cabeça (forro vinho, borda dourada), acima do topo da cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário roxo dos vampiros (casaco), secundário carvão-ameixa (capuz, punhos, botas), terciário vinho (forro da gola); topo = borda dourada da gola e ombros roxo-claros; acento = dourado da gola e olhos verde-limão; garras creme
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos à frente do corpo com as garras creme 1,5x abertas apontando à frente; tronco inclinado 12 graus pelo clipe
- Locomoção visível (pernas, rodas, asas): pernas com botas carvão sob a barra do casaco
