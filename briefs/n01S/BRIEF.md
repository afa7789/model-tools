# BRIEF n01S: Mutation (Invocadas, variantes e perks)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `punch+fist_slam`; nota: big tar-black fists on a hulking body, exposed ribcage
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Caixa torácica de ferro em creme-aço sobre o peito E a espinha com costelas nas costas (ícone); corpo de preto para piche-avermelhado  
  Veredito: manter: preto chapado some na sombra do chão

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): a caixa torácica de ferro creme-aço: três costelas largas no peito e, nas costas, a espinha com costelas por cima da corcunda e dos ombros
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): corpo piche-avermelhado (vinho escuro, primário) / ferro creme-aço das costelas e da espinha (secundário, o topo claro) / piche mais escuro em pés e pingos (terciário); acento: fenda vermelha viva no alto da cabeça e brasa vermelha entre as costelas
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): os dois punhos grandes de piche pendem à frente dos joelhos; sem arma; ombros largos, cabeça afundada à frente do peito
- Locomoção visível (pernas, rodas, asas): duas pernas grossas com pés largos
