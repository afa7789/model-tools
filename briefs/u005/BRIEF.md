# BRIEF u005: Necromancer (Undead)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `staff_point`; nota: cane topped with a green lantern in one hand, book in the other
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Manto de marrom para carvão-esverdeado; lanterna verde da bengala 1,5x erguida acima do ombro (ícone)  
  Veredito: manter: casacos marrons são blocos marrons idênticos (lembram ursos); carvão confirmado
- [M, impacto 2] Livro creme aberto na mão esquerda, 1,3x, à frente do peito; corpo curvado para a frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| casacos marrons do Undead (`u005`, `u009`, e invocadas) | blocos marrons; `u00D` isolado já lê claro | uma cor por função, como no passe 2: carvão, roxo, osso/gelo, oleado petróleo, ferrugem, cinza-campanha, cinza-chumbo |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
