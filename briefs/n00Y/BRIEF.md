# BRIEF n00Y: Elder Blademaster (Elf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab+slice_horizontal`; nota: one sword held point-down in reverse grip in right hand (engine housing at the hilt), left hand empty
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Aba do elmo-chaleira 1,4x mais larga com a coroa de pontas no topo (ícone): disco com coroa em planta, único na raça  
  Veredito: manter: igual ao n006 na partida; aba larga com coroa confirmado
- [S, impacto 2] Espada 1,4x no ombro, lâmina azul-clara viva (ícone de Magebane: espada atravessando orbe azul)  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `n006` ~ `n00Y` | iguais (teal, elmo dourado) | `n006` katana horizontal; `n00Y` aba larga com coroa, espada azul no ombro |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): elmo-chaleira de aba 1,8x larga e clara (disco creme em planta) com coroa de 5 pontas douradas grossas no topo; espada 1,4x de lâmina ciano viva no ombro direito, apontando para trás
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ameixa (casaco; par com o jade do n006) / creme (aba e copa do elmo) / latão (peitoral, bordas das ombreiras); topo claro = aba creme; acento = coroa dourada e lâmina ciano (fio mais claro em cima); luvas claras; botas e motor do punho em carvão (sai o preto)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): shoulder: a direita segura o punho-motor à frente do peito, a lâmina deita na ombreira direita e aponta para trás e para cima (30 graus); a esquerda pende e balança no walk; tronco ereto
- Locomoção visível (pernas, rodas, asas): pernas (botas altas carvão, joelheiras de latão)
