# BRIEF n014: Ice Queen (Northern)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: staff frost bolt; icy explosion
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Cabeça do cajado 1,5x em ciano vivo; coroa dourada mantida  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): coroa dourada alta de cinco pontas no topo da cabeça, mais a lanterna ciano grande na cabeça do cajado
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casaco longo violeta-orquídea (primário); gola-capa e barra lilás-gelo claras; coroa e aros dourados (topo claro); botas e luvas carvão-ameixa; acento: lanterna ciano viva do cajado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado inclinado à frente, com a lanterna ciano acima do ombro e perto do centro; braço esquerdo solto ao lado do corpo; tronco reto
- Locomoção visível (pernas, rodas, asas): duas pernas de botas escuras sob a barra do casaco
