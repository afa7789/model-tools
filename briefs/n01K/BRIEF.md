# BRIEF n01K: Suffocated Zombie (Undead)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop_2h+slice_2h`; nota: pitchfork in one hand, sack over head, breathing bag
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Corpo de azul vivo para ardósia-esverdeado; saco da cabeça 1,2x em creme (topo claro, ícone de Rot mostra o saco)  
  Veredito: manter, sobe: corpo azul-vivo com saco branco: no time azul só o saco aparece; ardósia confirmado
- [S, impacto 2] Forcado 1,3x inclinado à frente, dentes claros  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): forcado 1,3x nivelado à frente (travessa e três dentes claros passando da cabeça) e saco creme 1,2x na cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário ardósia-esverdeado (poncho, calça), secundário pele pálida esverdeada, terciário madeira; topo = saco creme; acento = válvula/bolsa do respirador em turquesa (nuca do saco e peito); botas carvão-esverdeado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos no forcado nivelado à frente (mão esquerda atrás no cabo, direita à frente), dentes à frente do corpo; corcunda, tronco 4 graus pelo clipe
- Locomoção visível (pernas, rodas, asas): pernas com bermuda rasgada e botas
