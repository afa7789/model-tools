# BRIEF n01M: Skeletal General (Invocadas, variantes e perks)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab+chop`; nota: one-hand sword, green lantern in the off hand, plate armour and cape
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Quepe alto de aba reta 1,2x e capa 1,2x mais larga  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): quepe alto de oficial em ferrugem-claro com aba reta escura e faixa verde larga, sobre capa larga em ferrugem nas costas; espada larga de aço claro deitada no ombro direito, cruzando para trás e para cima até atrás do quepe
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): capa e quepe em ferrugem alaranjado (primário, quepe mais claro no topo), armadura de placas cinza-aço com ombreiras claras (secundário), osso creme (terciário); botas escuras; faixa verde viva no quepe (acento no alto) e lanterna verde no cinto; sem azul, vermelho vivo ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): a mão direita segura a espada à frente do ombro direito, a lâmina deita no ombro e aponta para trás e para cima, com a ponta atrás do quepe; o braço esquerdo pende vazio e balança ao andar; lanterna verde presa ao cinto no quadril esquerdo; tronco reto
- Locomoção visível (pernas, rodas, asas): duas pernas com grevas de aço e botas, à frente da capa
