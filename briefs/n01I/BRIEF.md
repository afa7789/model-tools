# BRIEF n01I: Corrupted Ent (Corrupted)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `big_arm_slam`; nota: one oversized black clawed arm (unit's left, drags on the ground), other arm small; stump body
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Casca em marrom-ferrugem (a cor do ícone vem do peitoral do próprio modelo) no lugar do oliva; olho verde único 1,3x  
  Veredito: mudar: o topo lima já lê; oliva sobre pedra some. Ferrugem confirmado, olho 1,3x cortado (<2 px)
- [S, impacto 2] Borda do toco oco da cabeça em anel claro e lascado (ícone): de cima vira um aro reconhecível  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): aro creme lascado do toco oco no topo, com brasa lima no fundo (centro, lê dos dois lados) + braço esquerdo enorme em carvão com 4 garras grossas à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casca ferrugem 0x8E4A2A / gola marrom escura / braço-garra carvão arroxeado; topo claro = aro creme; pés marrom escuro; acento = lima no topo e no olho único (tamanho antigo, 1,3x cortado no veredito)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): brute: punho direito curto à frente do joelho, garra esquerda grande estendida à frente e para baixo; tronco inclinado pelo clipe
- Locomoção visível (pernas, rodas, asas): duas pernas curtas com pé em cunha
