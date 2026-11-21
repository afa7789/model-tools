# BRIEF h0A2: Heavy Gunner (Human)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `hipfire_sweep`; nota: heavy multi-barrel machine gun carried at the hip on a sling, ammo box on the back (not a double-barrel should
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)

Não fazer (cortado na revisão):
- Boca dos canos em latão claro (ponto claro na ponta da arma, para onde ela aponta) (sem mudança: metralhadora preta grande lê muito bem; é o modelo de "arma à frente")

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): metralhadora pesada de vários canos, grande e escura, à frente do corpo (cano a 28 graus), com a boca em latão claro; caixa de munição dourada nas costas.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): sem mudança: casaco oliva escuro, capuz oliva claro no topo, aço da arma, couro; acentos = balas douradas no alto das costas e boca dos canos em latão claro (F0C860; pedido do lote, a revisão final tinha cortado).
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem mudança: as duas mãos na barra de empunhadura, arma no quadril na linha do centro apontando à frente e para cima; tronco do clipe (4 graus).
- Locomoção visível (pernas, rodas, asas): pernas afastadas, botas cinza.
