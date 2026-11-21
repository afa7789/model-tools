# BRIEF u002: Skeleton Warrior (Invocadas, variantes e perks)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: spiked trench club in one hand, small plate shield on the other arm
- Papel: **shield** -> colunas idle/walk de data/unit_anim.tsv = `idle_shield` / `walk_shield`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 1] Trapos de sobretudo escuros nos ombros (ícone) para quebrar o osso inteiro; clava de espinhos no ombro  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): escudo de placa de aço à frente do corpo (borda de cima clara) e clava de madeira com cravos claros deitada no ombro direito, apontando para trás e para cima
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): osso creme no corpo (primário), trapos de sobretudo em carvão nos ombros e nas costas (secundário), aço do escudo e do capacete de aba, claro no topo (terciário); faixa verde viva em volta do capacete (acento no alto); sem azul, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): o antebraço esquerdo vai à frente e segura o escudo diante do corpo; a mão direita segura a clava à frente do ombro direito, deitada no ombro, apontando para trás e para cima; os dois braços ficam parados; tronco inclinado 6 graus
- Locomoção visível (pernas, rodas, asas): duas pernas de osso
