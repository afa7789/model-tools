# BRIEF h03A: Defender (Human)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab+shield_bash`; nota: tower shield on left arm, short trench knife in right hand, lantern on belt
- Papel: **shield** -> colunas idle/walk de data/unit_anim.tsv = `idle_shield` / `walk_shield`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Lanterna âmbar do cinto subida para o ombro direito ou para o topo do escudo  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): escudo-torre à frente do corpo com cruz creme; lanterna âmbar no topo do escudo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): verde-casaco (corpo) / aço-ardósia (escudo) / aço claro (capacete); topo claro = copa do capacete; acento = lanterna âmbar no topo do escudo; carvão no lugar do preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): braço esquerdo dobrado à frente segurando o escudo-torre diante do corpo; mão direita com faca larga baixa, ao lado/atrás do escudo, apontando à frente; tronco 6 graus
- Locomoção visível (pernas, rodas, asas): duas pernas com botas, abaixo da barra do casaco
