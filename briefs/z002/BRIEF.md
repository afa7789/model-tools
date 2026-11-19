# BRIEF z002: Flamegunner (Mech)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `hipfire_sweep`; nota: flamethrower nozzle with pilot flame held at the hip in both hands
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Bico do lança-chamas 2x com boca em sino e chama-piloto laranja 2x, apontado à frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)
- [S, impacto 1] Dois chifres do elmo 1,3x curvados para cima em dourado (ícone); sem crista  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): lança-chamas grosso nivelado à frente nas duas mãos, com boca em sino de latão e chama-piloto laranja na ponta
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): cobre queimado / laranja (capacete e ombreiras: o topo) / cinza-carvão (túnica) / couro marrom (avental e botas, escuros); acento saturado no alto: dois chifres dourados no capacete, e a chama-piloto laranja na ponta da arma; arma em latão e aço claro
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos no lança-chamas, na altura do quadril, nivelado à frente e passando do corpo; botijão atrás da mão direita; tronco pouco inclinado (papel fwd)
- Locomoção visível (pernas, rodas, asas): duas pernas com botas
- Par confundível (decisão do coordenador; texto do builder): z003 (o sargento tem capacete claro cor de osso com crista de espigões dourados e ombros de aço claro; esta é a de capacete e ombreiras cor de cobre, com dois chifres)
