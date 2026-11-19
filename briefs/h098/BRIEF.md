# BRIEF h098: Rocket Tank (Mech)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `vehicle`; ataque `keyed_recoil`; nota: model is a wheeled rocket tank (unit_anim.tsv said tracked): recoil; rack brace
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 3] Rack de seis foguetes 1,5x, inclinado a 45 graus, com as ogivas claras passando da moldura (ícone)  
  Veredito: manter: rack amarelo lê muito bem; 45° ok

## Par confundível
| tanques `h06T`/`h06S`/`h098` | `h098` resolvido pelo rack; os outros iguais | `h06T` baixo, mostarda, sem cúpula; `h06S` canhão longo e juba dourada |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): rack de seis foguetes amarelo, 1,5x, inclinado ~40 graus (o topo da caixa não sobe além de 4%), ogivas claras passando da moldura
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): amarelo (rack, topo) / petróleo escuro (casco, no lugar do vermelho vivo) / castanho (leão da proa); carvão no lugar do preto; rodas sem disco vermelho; acento: rack amarelo e tambores laranja (só este carro mantém os tambores)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem braços; rack apontando para a frente e para cima (osso `head`)
- Locomoção visível (pernas, rodas, asas): quatro rodas (pneu carvão, calota cinza)
