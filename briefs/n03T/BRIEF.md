# BRIEF n03T: Sagepaw Soulkeeper (Pandaren)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: long ladle in one hand, portable stove carried in front, red pot on back
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Trocar o chapéu de palha por capuz e gola em ocre (ícone)  
  Veredito: manter: idem; capuz ocre
- [S, impacto 1] Pote vermelho das costas de vinho-escuro com tampa clara; concha 1,5x mais grossa  
  Veredito: manter

## Par confundível
| pandas de chapéu (`n03E`, `n03T`, `n03G`, `n03O`, `n03M`, builder) | seis discos laranja | `n03O` sem chapéu (decisão), `n03T` capuz ocre, `n03M` chapéu laqueado jade, `n03G` chapéu jade escuro; `n03E` e builder ficam de palha |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): capuz ocre queimado com bico caído para trás e gola larga (no lugar do chapéu de palha) + fogareiro de ferro levado à frente no centro, com a concha grossa de brasa passando dele.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casaco cinza (primário), capuz e gola ocre queimado (secundário, o topo; longe da palha dourada clara de n03E), pote das costas vinho-escuro com tampa clara (terciário); topo claro = topo do capuz e tampa creme do pote; acento saturado = ocre do capuz no alto e brasa laranja no bojo da concha e na boca do fogareiro; ferro e pernas em carvão.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): fwd: mão esquerda leva a concha nivelada à frente (cabo atrás do quadril, bojo passando do fogareiro), mão direita no varal do fogareiro; tronco 4 graus.
- Locomoção visível (pernas, rodas, asas): pernas curtas carvão com pés claros sob a barra do casaco.
