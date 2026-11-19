# BRIEF n006: Blademaster (Elf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: katana horizontal slash
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Katana 1,4x empunhada na horizontal à frente, lâmina clara  
  Veredito: manter: elmo dourado lê, katana não aparece: horizontal à frente confirmado

Não fazer (cortado na revisão):
- Máscara de latão com uma costura vertical única (ícone) no lugar das duas fendas; gema azul do topo do elmo 1,5x (cortar: detalhe com menos de 2 px de jogo (~0,09 u) na câmera de partida)

## Par confundível
| `n006` ~ `n00Y` | iguais (teal, elmo dourado) | `n006` katana horizontal; `n00Y` aba larga com coroa, espada azul no ombro |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
