# BRIEF n02L: Twin Smiley (Invocadas, variantes e perks)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+cast_shoot`; nota: book / tablet clutched to the chest, smiling mask (no daggers)
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Vale a linha de e00E (mesmo GLB): capuz vinho, livro creme 1,5x  
  Veredito: manter: preto chapado some na sombra do chão

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): igual a `e00E` (mesmo GLB): livro-razão creme 1,5x e gordo (0,84 x 0,82 x 0,42 m) à frente do peito, deitado 30 graus, lombada vinho embaixo e fecho âmbar
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): igual a `e00E` (mesmo GLB): vinho-escuro (capuz, manto, corpo) / topo do capuz, manto e braços um tom acima / livro creme com folhas creme-claras
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): igual a `e00E` (mesmo GLB): stealth: os dois braços parados segurando o livro por baixo, um de cada lado
- Locomoção visível (pernas, rodas, asas): igual a `e00E` (mesmo GLB): duas pernas finas e longas (1,15x: quadril 0,86 -> 0,99 m), tronco mais curto
