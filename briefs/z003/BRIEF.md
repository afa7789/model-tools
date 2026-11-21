# BRIEF z003: Flamegunner Sergeant (Mech)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `hipfire_sweep`; nota: same hip-held flamethrower nozzle, spiked helmet
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Crista de cinco espigões dourados em leque 2x no elmo (a "coroa" do ícone) e gola alta de peitoral  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): crista de cinco espigões dourados em leque no topo do capacete claro (a coroa do sargento); nas mãos, o lança-chamas de dois canos nivelado à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): claro: osso (capacete) e aço claro (gola alta, ombreiras, peitoral: o topo) / petróleo escuro (túnica) / couro marrom (avental e botas, escuros); acento saturado no alto: a crista dourada; chamas-piloto laranja na ponta da arma; arma em latão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos no lança-chamas de dois canos, na altura do quadril, nivelado à frente e passando do corpo; botijão atrás da mão direita; tronco pouco inclinado (papel fwd)
- Locomoção visível (pernas, rodas, asas): duas pernas com botas
- Par confundível (decisão do coordenador; texto do builder): z002 (o soldado tem capacete e ombreiras cor de cobre queimado, com dois chifres e um cano só de boca em sino; esta é a de topo claro com a crista de espigões e dois canos)
