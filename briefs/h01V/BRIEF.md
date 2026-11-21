# BRIEF h01V: Lesser Vampire (Invocadas, variantes e perks)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab+chop`; nota: dagger in one hand, trench coat, small folded wings
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Casaco de marrom para o roxo da linha dos vampiros; asas pequenas semiabertas escuras  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): duas asas pequenas de morcego semiabertas, escuras, subindo atrás dos ombros (simétricas); 2a pista: faca de trincheira larga e clara à frente do corpo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casaco no roxo dos vampiros (primário), asas carvão-ameixa com nervura lilás (secundário), pele pálida creme (cabeça calva, mãos); topo = cabeça pálida; acento = lentes verde-limão dos óculos na testa; lâmina aço claro; botas carvão-ameixa
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): stealth: os dois braços dobrados à frente; mão direita com a faca apontando à frente, na horizontal; mão esquerda aberta adiante do corpo; o clipe inclina o tronco 12 graus
- Locomoção visível (pernas, rodas, asas): pernas e botas sob a barra do casaco; asas pequenas
