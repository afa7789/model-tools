# BRIEF n011: Hrimthrusa (Northern)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: hurls ice spear
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Parka de oliva para ocre-mostarda com gola de pelo creme (ícone); capuz pontudo 1,2x  
  Veredito: manter: marrom com dourado; lança à frente ok
- [S, impacto 2] Ponta de gelo da lança 1,5x, lança inclinada à frente (arremessador, alcance 380)  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): lança com ponta de gelo ciano larga, nivelada à frente do corpo, com a ponta no centro
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): parka ocre-mostarda (primário); capuz pontudo ocre claro e gola e punhos de pelo creme (topo claro); calça castanha, botas e mochila castanho-escuras; acentos: ponta de gelo ciano vivo, óculos e boia âmbar-laranja
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos na lança (esquerda atrás junto ao quadril, direita à frente); a lança aponta para a frente e um pouco para cima, com o cabo passando para trás do corpo; tronco quase reto
- Locomoção visível (pernas, rodas, asas): duas pernas curtas de botas escuras sob a saia da parka
