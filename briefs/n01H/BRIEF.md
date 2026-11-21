# BRIEF n01H: Corrupted Treant (Corrupted)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `big_arm_swipe+dual_chop`; nota: two long thin arms ending in claws, lantern head; no scythe
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Trocar o capuz escuro por dois galhos-galhada bifurcados saindo da cabeça (ícone); cabeça-gaiola com 3 barras creme sobre a luz verde  
  Veredito: mudar esforço: capa roxa lê; a "galhada" proposta é fina demais (<2 px) a menos que tenha 0,1 u de espessura: fazer 2 galhos grossos, sem barras na gaiola
- [S, impacto 2] Luz verde da gaiola 1,3x e aberta para cima (hoje só aparece de frente)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): dois galhos grossos bifurcados creme (meia-espessura 0,13 a 0,15 m = 0,11 a 0,12 u de diâmetro) saindo da nuca para os lados e para trás, com a cabeça-lanterna verde 1,3x aberta para cima entre eles; sem capuz, sem barras
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): madeira morta cor de osso 0xA2966E / capa de folhas roxa / garras e pés vinho-carvão; topo claro = galhada creme; acento = luz verde da cabeça
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): brute: os dois braços caídos com as garras à frente dos joelhos; tronco inclinado pelo clipe
- Locomoção visível (pernas, rodas, asas): duas pernas, canela um tom abaixo, pés escuros
