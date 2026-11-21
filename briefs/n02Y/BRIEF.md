# BRIEF n02Y: Ogre Lord (Desert)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: sledgehammer in the right hand, round shield on the left arm; two heads
- Papel: **shield** -> colunas idle/walk de data/unit_anim.tsv = `idle_shield` / `walk_shield`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Jaqueta oliva trocada por ferrugem da raça (hoje oliva, laranja, cinza, preto, creme e marrom: 6 matizes)  
  Veredito: manter: as duas cabeças/gola brancas leem muito bem; só a jaqueta
- [M, impacto 1] Marreta com cabeça 1,3x; gola-funil única larga unindo as duas cabeças (ícone)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): duas cabeças de capuz creme lado a lado numa gola-funil única, larga e clara, no topo e no centro; escudo redondo de aro grosso com bossa laranja à frente. Par n02X (Ogre): ele tem uma cabeça de capuz ferrugem escuro e a chave no ombro; este é claro no topo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): creme (capuzes) e cinza-claro (gola-funil): topo claro, maior superfície vista de cima / ombreiras ardósia com friso dourado (saiu o preto) / jaqueta ferrugem da raça (saiu o oliva) e pele laranja; calça e botas marrom-escuras; acento = bossa laranja do escudo e fendas âmbar dos olhos
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): shield: braço esquerdo dobrado com o escudo redondo à frente do corpo; mão direita baixa com a marreta de cabeça 1,3x cinza-clara apontando à frente ao lado do escudo; tronco 6 graus (clipe)
- Locomoção visível (pernas, rodas, asas): pernas grossas de bota
