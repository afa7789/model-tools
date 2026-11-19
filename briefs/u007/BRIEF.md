# BRIEF u007: Plague Bearer (Undead)

## Na partida
- Altura: 1.65 u = ~36 pixels de jogo (~50 px a 720p). `UNIT_HEIGHT=1.65` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~5% da altura dele (num bípede de 2,7 m: 0.15 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: censer overhand smash
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Pele de rosa para verde-acinzentado doentio (as três skills são verdes: Pestilence, Infection, Rot)  
  Veredito: manter, sobe: rosa enorme (H 1,65 u): lê, mas como "carne" igual ao Flesh Golem; verde-doente confirmado
- [M, impacto 2] Incensário 1,5x erguido na corrente, com fumaça verde viva no topo  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `u007` ~ `n00E` | rosa enorme x escuro com dourado: **já separam em cor**; `u007` lê como "carne" | `u007` verde-doente para bater com as skills |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): incensário de latão 1,5x erguido na corrente pela mão direita à frente do peito, com fumaça verde viva subindo acima do punho (topo)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário pele verde-doente (amarelado), secundário avental cinza-chumbo, terciário latão do incensário e vinho (antebraço enfaixado); topo = cabeça/ombros verde-claros e fumaça; acento = fumaça verde viva no alto (incensário e cano do ombro); botas carvão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): punho esquerdo pendendo à frente do joelho; braço direito erguido segura a corrente do incensário à frente do peito; tronco 16 graus pelo clipe
- Locomoção visível (pernas, rodas, asas): pernas grossas com botas carvão
