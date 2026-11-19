# BRIEF h034: Elemental Of Earth (Elemental)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop_2h+big_arm_swipe`; nota: rock golem: two-fist smash, then a sweep (the hand-keyed overhead flung its hand cloth)
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Corpo em arenito ocre (a cor dos ícones de Earthquake/Aftershock) no lugar do cinza-escuro; laje clara atravessada sobre os dois ombros como canga (retângulo em planta)  
  Veredito: manter: cinza-marrom escuro, igual ao h03N menor; ocre + laje confirmado
- [M, impacto 2] Torso em cunha 1,2x mais largo no alto e pernas 0,85x (ícone: "top-heavy")  
  Veredito: manter

## Par confundível
| `h034` ~ `h03N` | iguais, só o tamanho difere | `h034` ocre com laje clara; `h03N` mantém a tora e ganha crista |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): laje de pedra clara (creme) de cantos chanfrados, deitada atravessada sobre os dois ombros e as costas, mais larga que os ombros, com um cristal laranja no meio do topo; na câmera de partida, de perfil, ela aparece como uma grande placa clara oval por cima do tronco; a cabeça sai à frente dela
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ocre escuro (tronco e braços) / ocre claro (ombros e cabeça) / marrom-terra (punhos e pés); topo = laje creme; acento = cristal laranja no topo da laje e fenda laranja dos olhos
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): bruto sem arma: os dois punhos escuros pendem à frente dos joelhos, ombros largos, tronco inclinado à frente; igual parado e andando
- Locomoção visível (pernas, rodas, asas): duas pernas curtas e grossas de pedra
