# BRIEF n022: Archer (Elf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `bow`; nota: longbow
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Capuz e ombros em teal claro (ícone) sobre o corpo marinho: topo claro, base escura  
  Veredito: mudar: rebaixar: ERRO dos passes 1 e 2: o arco aparece na partida como barra clara horizontal de ~35 px, é a peça mais legível do Elf. Não engrossar; só capuz teal claro
- [M, impacto 3] Arco 2x mais grosso em madeira clara, empunhado à frente; aljava alta nas costas com penas creme  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `n022` ~ `n023` | iguais, um tom de diferença | `n023` capuz, lenço e arco dourados |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): capuz com bico e murça (gola do capuz sobre os ombros) em teal claro com barra lima, no topo e no centro; o arco longo de madeira clara, deitado à frente nas duas mãos, é a arma
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ardósia esverdeada (ombros, casaco) / teal claro (capuz e murça, topo) / madeira clara e creme (arco, orelhas, penas da aljava, polainas); acento lima saturado na faixa do capuz e na barra da murça; pés escuros; sem preto chapado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos no arco longo, deitado e nivelado à frente à altura do peito, apontando para a frente e passando do corpo (a ponta de trás sai atrás do quadril); aljava alta nas costas; tronco inclinado 4 graus
- Locomoção visível (pernas, rodas, asas): duas pernas (coxa teal, canela e bota escuras) abaixo do casaco
