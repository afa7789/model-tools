# BRIEF hfoo: Footman (Human)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab_2h+slice_2h`; nota: bolt-action rifle with fixed bayonet, two hands; no sword or shield
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Idle de baioneta: fuzil apontado à frente e para baixo, passando do corpo (é corpo a corpo, alcance 90)  
  Veredito: manter, sobe: capacete cinza + oliva sobre pedra; fuzil vertical invisível. Idle de baioneta (idle 1) é o item de maior retorno da raça
- [S, impacto 1] Topo do capacete em aço claro (hoje cinza-médio) e ombros um tom acima do casaco  
  Veredito: manter

## Par confundível
| `hfoo` ~ `hrif` ~ `h05C` | **já separam**: oliva/capacete, capa marrom, casaco ferrugem | só a arma: idle 1 nos três, com comprimentos diferentes |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): fuzil curto e grosso (2,3 m) com baioneta larga clara (creme) em guarda baixa, saindo ~1,3 m à frente do corpo; capacete de aba larga em aço claro com faixa dourada
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): oliva-cáqui (casaco) / marrom-couro (correias X, cartucheiras) / perneira creme; topo claro = copa do capacete em aço claro + ombros um tom acima; acento = faixa dourada do capacete, tampas douradas das cartucheiras e lâmina creme; coronha marrom-média e cano em aço médio; gola cáqui (saiu o azul); sola e faixa dos olhos em carvão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): papel fwd: as duas mãos no fuzil (esquerda na coronha junto ao quadril, direita no meio do cano), arma aponta à frente e para baixo (ponta a ~1,0 m do chão); tronco 4 graus (clipe). Fuzil com 2,3 m de ponta a ponta, o MAIS CURTO dos atiradores da raça (hrif 3,36 m; h05C 4,26 m)
- Locomoção visível (pernas, rodas, asas): duas pernas (calça larga, perneira creme, bota)
