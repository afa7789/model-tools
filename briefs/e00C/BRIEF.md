# BRIEF e00C: Ancient Keeper (Nature)

## Na partida
- Altura: 1.52 u = ~33 pixels de jogo (~46 px a 720p). `UNIT_HEIGHT=1.52` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.16 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: root-legged tree flings sap; revitalize
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Lanternas verdes penduradas na galhada 2,5x, uma em cada ponta externa, em verde vivo (ícone); galhada 1,3x mais aberta  
  Veredito: manter: não verificada na partida (só sheet)
- [S, impacto 2] Máscara de caveira de cervo em creme na cabeça; tirar o verde dos pés  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): galhada larga e aberta em osso-creme com uma lanterna verde viva grande pendurada em cada ponta de fora (peça de topo da lendária), sobre uma máscara de crânio de cervo creme.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário castanho de casca (tronco, braços, pernas), secundário verde-musgo (ombreiras, braçadeiras, costas), terciário osso-creme (máscara e galhada: o topo claro); acento = as duas lanternas verde vivo no alto e a bola de seiva verde na mão direita; pernas e pés em casca escura, sem verde.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): os dois braços grossos dobrados à frente do peito, punhos adiante; a mão direita leva uma bola de seiva verde (o que ela arremessa); não há arma; tronco levemente inclinado.
- Locomoção visível (pernas, rodas, asas): duas pernas-raiz curtas e grossas em casca escura.
