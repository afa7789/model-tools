# BRIEF n013: Ancient Wandigoo (Northern)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `keyed_sweep+keyed_overhead`; nota: huge ape arms with claws, spiked back, no weapon
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Fileira de espinhos de gelo ciano 1,5x da nuca à cintura e dois chifres curtos de gelo na cabeça  
  Veredito: manter: idem; sela cinza-azulada sobe para impacto 3
- [S, impacto 2] Pelo do dorso em cinza-azulado (sela escura) para não sumir em pedra clara  
  Veredito: manter

## Par confundível
| `n012` ~ `n013` ~ `n018` ~ `n017` | quatro brancos | `n012` manto marrom; `n013` sela cinza-azulada e espinhos ciano; `n018` arnês escuro largo |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): fileira de espinhos de gelo ciano-esverdeado, grossos, da nuca à cintura (no centro das costas) sobre uma sela de pelo cinza-azulado escuro; dois chifres curtos de gelo na cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): branco-lilás (cabeça, ombros, braços, pernas) / cinza-azulado escuro (sela: corcova dos ombros e dorso) / roxo (face, punhos, pés); topo = cabeça e ombros claros; acento = espinhos e chifres ciano-esverdeado saturado no alto, olhos laranja; nada de azul ou vermelho vivo em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem arma (papel brute): os dois punhos roxos enormes com garras creme pendem à frente dos joelhos; ombros muito largos, tronco curvado para a frente, cabeça baixa à frente
- Locomoção visível (pernas, rodas, asas): duas pernas grossas brancas com pés roxos
