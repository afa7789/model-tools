# BRIEF u003: Greater Skeletal Mage (Invocadas, variantes e perks)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `staff_point`; nota: two-hand staff with a forked head, pack on back
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Dois isoladores cerâmicos creme no topo da mochila-tambor com faísca verde entre eles (ícone); cajado bifurcado com arco verde  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cajado bifurcado com arco verde entre os dentes, inclinado à frente e acima do capuz; 2a pista: dois isoladores cerâmicos creme com faísca verde no topo da mochila-tambor
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): manto marrom-ferrugem (primário), capuz um tom acima, ombreiras cáqui e mochila cinza-esverdeada; topo = isoladores creme; acento = arco verde vivo da forquilha e faísca entre os isoladores; osso creme (crânio, mãos, pés)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): caster: mão direita segura o cajado inclinado à frente (ponteira atrás do pé, forquilha à frente e acima da cabeça); mão esquerda livre pendendo; tronco reto
- Locomoção visível (pernas, rodas, asas): duas pernas de osso sob a barra do manto
