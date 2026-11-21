# BRIEF n00D: Skeleton Archer (Invocadas, variantes e perks)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `shoot_2h`; nota: bolt-action rifle held in both hands (no bow)
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)

Não fazer (cortado na revisão):
- Bandoleira de cartuchos 1,3x em latão claro na diagonal (ícone) (cortar: detalhe com menos de 2 px de jogo (~0,09 u) na câmera de partida)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): fuzil de ferrolho grosso nivelado à frente (coronha de madeira marrom, cano de aço claro), passando do corpo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): osso creme no corpo inteiro (primário), quepe marrom médio no topo (secundário), madeira do fuzil (terciário); faixa verde viva em volta do quepe (acento no alto); sem azul, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos no fuzil, nivelado à frente à altura do peito, coronha atrás do quadril; tronco inclinado 4 graus
- Locomoção visível (pernas, rodas, asas): duas pernas de osso
