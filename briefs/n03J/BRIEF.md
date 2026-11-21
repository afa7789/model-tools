# BRIEF n03J: Ironpaw Guardian (Pandaren)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop_2h+spin_2h`; nota: tall pole with a T-shaped head (mash paddle), heavy gauntlets
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 1] Pá de mosto com cabeça em T 1,3x inclinada à frente; três tachas octogonais douradas na barra do avental (ícone)  
  Veredito: mudar: tronco vermelho vivo grande sobre disco: R15 que os dois passes não listaram; vinho ou jade

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): pá de mosto de cabo grosso com travessa em T clara e larga (1,3x) inclinada à frente, passando do corpo; cabeça de panda branca descoberta (sem chapéu) entre ombreiras de latão.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): tronco e pernas cinza-ardósia (primário), avental e mochila em ameixa/vinho-púrpura no lugar do vermelho (secundário), manoplas castanhas (terciário); topo claro = cabeça branca e travessa creme da pá; acento saturado no alto = latão dourado das ombreiras (e três tachas douradas na barra do avental).
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): fwd: as duas mãos no cabo, ponta do cabo atrás do quadril direito, travessa em T à frente e para cima; tronco 4 graus.
- Locomoção visível (pernas, rodas, asas): pernas grossas com botas escuras de cano largo.
