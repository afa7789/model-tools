# BRIEF e00D: Treant (Invocadas, variantes e perks)

## Na partida
- Altura: 0.79 u = ~17 pixels de jogo (~24 px a 720p). `UNIT_HEIGHT=0.79` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~11% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `punch+fist_slam`; nota: big clawed wooden hands on long arms, tree-trunk body
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Topo da cabeça em toco cortado com anéis de madeira claros (visto de cima) e espinhos nos ombros (skill Thorns)  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cabeça em toco cortado: topo chato e largo de madeira clara com um anel, visto de cima; espinhos claros nos ombros de musgo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casca marrom (primário), musgo verde-oliva nos ombros (secundário), madeira clara creme no topo do toco, nos espinhos e nas garras (terciário, topo claro); raízes escuras nos pés; acento = broto lima vivo na borda do toco e olhos lima
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): papel brute: tronco inclinado, ombros largos, os dois braços longos parados com os punhos de garras pendendo à frente dos joelhos; sem arma
- Locomoção visível (pernas, rodas, asas): duas pernas grossas de tronco com pés de raiz
