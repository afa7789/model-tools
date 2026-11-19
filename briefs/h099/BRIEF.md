# BRIEF h099: Assault Tank (Mech)

## Na partida
- Altura: 1.02 u = ~22 pixels de jogo (~31 px a 720p). `UNIT_HEIGHT=1.02` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `vehicle`; ataque `keyed_recoil`; nota: model is a wheeled assault tank (unit_anim.tsv said tracked): heavy shell recoil
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 3] Cano único 1,6x passando da lâmina; tirar um dos dois tubos traseiros (leem como segundo canhão)  
  Veredito: manter: andador cinza-escuro com canhão: par com n02J não separa
- [S, impacto 2] Lâmina frontal com vinco central e borda amarela mantida; carroceria vermelho para ferrugem escuro  
  Veredito: manter

## Par confundível
| `h099` ~ `n02J` | iguais (andador cinza com canhão): par novo | `n02J` visor amarelo alto e faixas de alerta no topo; `h099` ferrugem escuro |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): um cano só, longo (1,6x) e nivelado, passando da lâmina; lâmina em V com vinco central e borda amarela
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ferrugem claro (cúpula e convés, topo) / ferrugem escuro (casco) / marrom escuro (para-lamas, motor); cano cinza; lâmina aço com borda amarela; acento: fornalha laranja no topo da cúpula
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem braços; cano nivelado para a frente (osso `head`); uma chaminé só, central (duas liam como segundo canhão)
- Locomoção visível (pernas, rodas, asas): quatro rodas (pneu carvão, calota marrom)
