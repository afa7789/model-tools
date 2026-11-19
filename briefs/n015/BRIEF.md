# BRIEF n015: Ice Troll Shadow Priest (Northern)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: voodoo staff; ice barrier
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Manto de marrom para índigo-preto ("sombra") com o capuz pontudo; orelhas longas saindo do capuz (ícone)  
  Veredito: manter
- [S, impacto 2] Cristal de gelo do cajado no topo (hoje pende embaixo, perto do chão)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): capuz pontudo índigo com as duas orelhas longas turquesa saindo dos lados, mais o cristal de gelo ciano no topo do cajado
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): manto índigo-sombra escuro (primário); capuz índigo um tom acima; orelhas, rosto e mãos turquesa-claros; gola e aro do cajado creme-osso; pernas índigo-escuras e botas turquesa-escuras; acento: cristal de gelo ciano vivo no topo do cajado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): corpo curvado para a frente; mão direita segura o cajado inclinado à frente, com o cristal acima do ombro; braço esquerdo solto ao lado do corpo
- Locomoção visível (pernas, rodas, asas): duas pernas escuras de botas turquesa-escuras sob a barra do manto
