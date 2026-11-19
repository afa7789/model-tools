# BRIEF h06T: Light Tank (Mech)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `vehicle`; ataque `keyed_recoil`; nota: model is a wheeled tank (unit_anim.tsv said tracked): gun recoil
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 3] Trocar a lâmina larga por para-choque estreito em V e tirar a cúpula: canhão de convés fino; carroceria amarelo-mostarda dominante  
  Veredito: manter: tanques são todos amarelo/laranja com rodas vermelhas: família não separa; uma cor por carro confirmado

## Par confundível
| tanques `h06T`/`h06S`/`h098` | `h098` resolvido pelo rack; os outros iguais | `h06T` baixo, mostarda, sem cúpula; `h06S` canhão longo e juba dourada |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): canhão de convés escuro, nivelado à frente, sobre casco baixo mostarda sem cúpula
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): mostarda (casco) / mostarda claro (convés, topo) / oliva escuro (para-lamas, motor); canhão cinza-chumbo; acento: lanterna laranja em cima do motor; pneus carvão. Único carro amarelo no corpo
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem braços; canhão de convés nivelado apontando para a frente, passando do para-choque estreito em V (osso `head`: o recuo continua)
- Locomoção visível (pernas, rodas, asas): quatro rodas (pneu carvão, calota mostarda escuro); uma chaminé central atrás mantém a altura da caixa antiga
