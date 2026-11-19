# BRIEF n012: Wandigoo (Northern)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `keyed_overhead+punch`; nota: long ape arms with claws, no weapon
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Manto de pelo marrom sobre os ombros (junta com os antebraços marrons que já tem) e sem espinhos  
  Veredito: manter: macaco branco = urso branco = lobo branco na partida, mais os quadrados brancos do FX de gelo; manto marrom confirmado

## Par confundível
| `n012` ~ `n013` ~ `n018` ~ `n017` | quatro brancos | `n012` manto marrom; `n013` sela cinza-azulada e espinhos ciano; `n018` arnês escuro largo |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): manto de pelo marrom cobrindo os ombros e o alto das costas (ombreiras e corcunda rombuda, sem espinhos), no mesmo marrom dos antebraços; em cima da mochila, a lanterna laranja
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): branco-lilás (cabeça, peito, braços) / marrom quente (manto, ombreiras, antebraços) / roxo-acinzentado (focinho, punhos, pés); topo = cabeça clara à frente do manto; acento = lanterna laranja no alto das costas e olhos laranja; madeira cinza da mochila; nada de azul ou vermelho
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem arma (papel brute): os dois punhos roxos com garras creme pendem à frente dos joelhos, cotovelos um pouco abertos; tronco curvado para a frente, cabeça afundada entre os ombros
- Locomoção visível (pernas, rodas, asas): duas pernas curtas e grossas (cinza-lilás) com pés roxos
