# BRIEF h06S: Heavy Tank (Mech)

## Na partida
- Altura: 1.04 u = ~23 pixels de jogo (~31 px a 720p). `UNIT_HEIGHT=1.04` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.23 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `vehicle`; ataque `keyed_recoil`; nota: turret cannon on a FOUR-WHEEL chassis (spoked wheels, no tracks) with a lion-face ram
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 2] Canhão da torre 1,6x passando da cara de leão; juba do leão em anel dourado só neste  
  Veredito: manter: idem

## Par confundível
| tanques `h06T`/`h06S`/`h098` | `h098` resolvido pelo rack; os outros iguais | `h06T` baixo, mostarda, sem cúpula; `h06S` canhão longo e juba dourada |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): canhão longo (1,6x), escuro e nivelado, passando da cara de leão; juba em colar dourado mais largo que o casco, com mechas por cima das rodas da frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): osso (torre e convés, topo claro) / marrom óxido (casco) / ferro cinza (para-lamas de trás, motor); canhão cinza-chumbo; acento: juba dourada e escotilha dourada. Dourado só na juba
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem braços; canhão da torre nivelado para a frente (osso `head`)
- Locomoção visível (pernas, rodas, asas): quatro rodas (pneu carvão, calota cinza-osso); motor atrás como contrapeso do canhão sobre o disco
