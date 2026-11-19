# BRIEF n03I: Echofoot Mystic (Pandaren)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: folding war fan in one hand, red teapot in the other
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Manto de azul-cobalto para ameixa ou jade-escuro; cachecol ciano mantido  
  Veredito: manter: manto azul sobre disco azul: confirmado
- [S, impacto 2] Leque de guerra aberto 1,3x em creme, erguido ao lado (semicírculo em planta); lentes dos óculos ciano 1,3x  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): leque de guerra aberto creme 1,3x, deitado à frente do corpo (semicírculo em planta), borda da frente erguida
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): manto ameixa / calça castanha / botas palha; cabeça creme clara no topo; acento = cachecol e lentes ciano; leque creme; bule cobre; sem azul-cobalto nem vermelho vivo
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão esquerda segura o leque aberto à frente do peito (parada); mão direita pende com o bule; tronco reto (caster)
- Locomoção visível (pernas, rodas, asas): pernas curtas de calça castanha e botas claras
