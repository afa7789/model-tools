# BRIEF n02M: Goblin Rocketeer (Mech)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `keyed_back_tube_fire`; nota: rocket tube strapped vertically on the BACK, hands empty (not a shoulder bazooka)
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Tubo inclinado 45 graus sobre o ombro apontando à frente, 1,5x, com ogiva vermelha do foguete saindo da boca  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)
- [S, impacto 1] Elmo-domo de aba larga 1,2x (ícone) em aço claro  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): tubo de foguete grosso no ombro, nivelado à frente, com a ogiva laranja-vermelha saindo da boca e o funil dourado do escape atrás
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): verde-azinhavre claro (o tubo: a maior peça vista de cima) / aço claro (capacete-domo de aba larga, o topo) / petróleo-verde (jaqueta e ombreiras), calça carvão e botas escuras; acento saturado no alto: ogiva laranja-vermelha na boca do tubo; boca e escape dourados; luvas de couro marrom
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): tubo no ombro direito, nivelado à frente e passando do corpo; a mão direita segura o punho debaixo do tubo, a esquerda cruza o peito e apoia a frente dele; tronco pouco inclinado (papel fwd)
- Locomoção visível (pernas, rodas, asas): duas pernas curtas com botas
