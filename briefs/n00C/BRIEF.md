# BRIEF n00C: Skeletal Hero (Invocadas, variantes e perks)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab_2h+slice_2h+spin_2h`; nota: summon: skeletal hero two-hand blade
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Casaco de marrom para cinza-chumbo de oficial com gorjal de aço (ícone); lâmina de duas mãos apontada à frente  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): gládio de haste de duas mãos nivelado à frente: cabo de madeira grosso e lâmina larga em folha de aço claro na ponta, passando do corpo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casaco cinza-chumbo (primário, saia um tom abaixo), ombros e quepe em cinza um tom acima, gorjal de aço claro no pescoço; pés de osso creme; faixa verde viva no quepe (acento no alto); sem azul, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos no cabo do gládio, nivelado à frente à altura do peito, cabo saindo atrás do quadril; tronco inclinado 4 graus
- Locomoção visível (pernas, rodas, asas): duas pernas de osso sob a barra do casaco
