# BRIEF n02T: Fire Gnoll (Desert)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: shovel in one hand, flaming pitchfork/torch in the other, bucket; no crossbow on the model
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Besta nas mãos com virote em chamas na ponta (os 3 ícones de skill mostram tiro: Heavy Bolt, Elite Fowlhunter, Searing Arrows); tirar a pá  
  Veredito: manter: idem; capuz laranja-queimado é o que separa do n02S na partida
- [M, impacto 3] Capuz laranja-queimado com as duas orelhas altas atravessando e máscara de gás de focinho comprido em creme (ícone)  
  Veredito: manter

## Par confundível
| `n02S` ~ `n02T` | iguais (hastes areia) | `n02T` capuz laranja-queimado; `n02S` cinza-creme; besta na horizontal nos dois |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
