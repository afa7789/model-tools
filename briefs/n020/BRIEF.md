# BRIEF n020: Royal Assassin (Nightelf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `dual_stab`; nota: two daggers, one in each hand
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Duas adagas cruzadas à frente e um crescente de prata no topo do capuz (ícone de One with the Shadows mostra a lua)  
  Veredito: manter: idem
- [S, impacto 1] Capa teal 1,2x mais larga atrás (trapézio em planta)  
  Veredito: manter

## Par confundível
| `e001` ~ `e003` ~ `e004` e o resto do Nightelf | 9 vultos iguais | uma cor de topo por unidade: `e001` capuz alto cinza-claro, `e003` rabo de cavalo azul, `e004` pluma branca e arco lunar claro; `n020` crescente de prata |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
