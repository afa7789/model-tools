# BRIEF n02S: Gnoll (Desert)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: shovel held in both hands; crossbow with a fuse-bomb bolt is slung on the BACK, not in the hands
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Besta nas mãos apontada à frente; pá vai para as costas  
  Veredito: manter: gnolls são hastes cor de areia; a pá vertical some. Besta na horizontal confirmado; máscara costurada cortada (<2 px)

Não fazer (cortado na revisão):
- Máscara pálida costurada (creme com uma costura vertical escura) cobrindo o focinho e orelhas 1,3x (ícone) (cortar: detalhe com menos de 2 px de jogo (~0,09 u) na câmera de partida)

## Par confundível
| `n02S` ~ `n02T` | iguais (hastes areia) | `n02T` capuz laranja-queimado; `n02S` cinza-creme; besta na horizontal nos dois |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): besta de coronha escura com arco largo azul-petróleo e virote-bomba aceso na ponta, nivelada à frente; segundo: lenço verde-água nos ombros (o que o separa do `n02T` de capuz laranja)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): cinza-creme claro (pelo, cabeça) / cinza-creme escuro (tronco baixo) / marrom-carvão (pernas, crina, madeira); topo claro = cabeça e focinho; acento = lenço verde-água nos ombros e chama laranja do virote; sem areia, sem preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos na besta (esquerda atrás, perto da coronha; direita à frente), besta aponta à frente passando do focinho; pá deitada em diagonal nas costas; tronco curvado de hiena
- Locomoção visível (pernas, rodas, asas): duas pernas digitígradas em marrom-carvão
