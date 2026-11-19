# BRIEF n01L: Greater Skeleton Archer (Invocadas, variantes e perks)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `shoot_2h`; nota: long rifle held in both hands (no bow), coat and helmet
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Casaco de marrom para cinza-campanha azulado; fuzil 1,5x nivelado à frente; lanterna verde subida para o topo da mochila  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): fuzil longo nivelado à frente (coronha de madeira larga, cano de aço escuro, freio de boca claro), passando bem do corpo; lanterna verde no topo da mochila, atrás da cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casaco cinza-campanha azulado claro (primário), capacete de aço claro no topo (secundário), madeira do fuzil e mochila oliva-escura (terciário); pés de osso creme; lanterna verde viva no topo da mochila (acento no alto); sem azul vivo, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos no fuzil, nivelado à frente à altura do peito, coronha saindo atrás do quadril; tronco inclinado 4 graus
- Locomoção visível (pernas, rodas, asas): duas pernas de osso sob a barra do casaco
