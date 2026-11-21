# BRIEF n02K: Twin Weeper (Invocadas, variantes e perks)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: spoked valve wheel gripped in one hand, fat hooded body, weeping mask (no daggers)
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Capuz em vinho-castanho manchado (ícone) no lugar do preto; volante de válvula 1,5x em latão, erguido à frente  
  Veredito: manter: preto chapado some na sombra do chão

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): volante de válvula em latão 1,5x (raio 0,30 -> 0,45 m, aro de 0,18 m, quatro raios, cubo), erguido à frente do peito nas duas mãos e inclinado 45 graus como volante de direção: lê de cima e dos dois perfis
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): vinho-castanho (capuz, manto, corpo) / topo do capuz, manto e ombros um tom acima / remendos chapados mais escuros e um ocre (o manchado); máscara creme chorosa; acento = latão amarelo do volante; pés e sola vinho bem escuro; nenhum preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): stealth: os dois braços parados à frente, um punho de cada lado do aro; tronco 12 graus (clipe); o volante fica no antebraço direito (o que golpeia)
- Locomoção visível (pernas, rodas, asas): duas pernas curtas abertas para baixo; criança baixa e gorda, altura igual (TOP 2,70)
