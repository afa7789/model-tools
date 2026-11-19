# BRIEF o002: Grunt (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: axe diagonal chop
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Capuz pontudo com gola larga rasgada caindo sobre os ombros, em vermelho-ferrugem (ícone)  
  Veredito: manter: pele verde + cinza; par com o004 não separa
- [S, impacto 2] Machado 1,5x empunhado à frente e para fora, fio creme  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `o002` ~ `o004` | iguais (verde + cinza) | `o002` capuz ferrugem; `o004` chifres creme |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): capuz pontudo em ferrugem com gola larga rasgada caindo sobre os ombros (a maior superfície vista de cima), e o machado 1,5x de lâmina larga deitada com fio creme, à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele verde 0x4B5E48 / capuz e gola ferrugem 0xA34E26 (topo mais claro 0xC2683A, barra 0x7C3A20) / aço 0x7E7A84 com fio creme 0xEADFB8; saiote vinho 0x5E2A22; botas e cinto carvão 0x3A3432 (era preto); acento: lampião âmbar 0xFF9A1E no topo da mochila e fenda dos olhos acesa 0xFFB020; nada de creme na cabeça além das presas curtas (chifres creme são do o004)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): fwd: as duas mãos no cabo, machado nivelado à frente e de leve atravessado (pomo atrás do quadril direito, lâmina à frente passando do corpo, deitada para fora); tronco 4 graus (clipe)
- Locomoção visível (pernas, rodas, asas): duas pernas grossas com botas, sob o saiote curto
