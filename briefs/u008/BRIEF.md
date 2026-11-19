# BRIEF u008: Greater Ghoul (Invocadas, variantes e perks)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `claw_rake+dual_chop`; nota: heavy clawed gauntlets on both ape-like arms, skull hood
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Colar de aço grosso em volta da caveira pequena (anel em planta) e duas correntes cruzadas no dorso (ícone)  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): o colar de aço grosso em volta da caveira pequena (um anel de aço visto de cima) e as duas correntes de aço escuro cruzadas em X no dorso
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): corpo creme-rosado (primário) / manoplas de couro castanho-escuro com garras ocre (secundário) / aço cinza do colar e aço escuro das correntes, com elos claros (terciário); caveira branca no topo; acento: olhos verdes vivos na caveira
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas manoplas com garras pendem à frente dos joelhos; sem arma; tronco curvado para a frente, ombros largos
- Locomoção visível (pernas, rodas, asas): duas pernas curtas dobradas e os braços de gorila apoiados à frente
