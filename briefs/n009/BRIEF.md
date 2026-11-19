# BRIEF n009: Chaos Warrior (Chaos)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `slice_horizontal+chop`; nota: one-hand hooked sickle blade in right hand, left hand empty
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Tirar os espinhos/chifres do elmo do Warrior (elmo liso de ponta com viseira em T vermelha); chifres ficam só no Champion  
  Veredito: manter: par n009/n00Z não se separa na partida: os dois são bloco preto com laranja; elmo liso x chifres creme confirmado como necessário
- [S, impacto 2] Foice com lâmina em crescente 1,6x e fio creme, empunhada à frente e para fora (como o crescente do ícone de Cleaving Attack)  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `n009` ~ `n00Z` | iguais (preto + laranja) | `n009` elmo liso com viseira vermelha, foice creme à frente; `n00Z` chifres creme 1,6x e lâmina de fio verde no ombro |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
