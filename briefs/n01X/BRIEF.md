# BRIEF n01X: Iron Golem (Mech)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `keyed_sweep+punch+keyed_overhead`; nota: huge iron fists, no weapon
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Porta de fornalha em arco 3x no ventre com chama amarelo-laranja viva, e chaminé curta com brasa no topo do barril (ícone)  
  Veredito: manter: golems cinza-azulados com dourado, iguais entre si; fornalha/chaminé confirmado
- [M, impacto 2] Aros de barril em latão claro (3 faixas) no tronco: blocos de valor num corpo hoje todo cinza-escuro  
  Veredito: manter

## Par confundível
| `n01X` ~ `n024` | iguais (cinza-azulado + dourado) | `n01X` fornalha acesa e chaminé; `n024` chifres brancos e coroa |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
