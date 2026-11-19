# BRIEF u009: Mighty Necromancer (Undead)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot+staff_point`; nota: tall staff with green flame head, green fire in the free hand
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Chifres de osso do capuz 1,5x em creme (ícone) e manto em roxo-escuro (a cor que o modelo já usa no peito)  
  Veredito: manter: idem; roxo
- [S, impacto 2] Cristal verde do cajado mantido 1,2x; fogo verde da mão livre erguido  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| casacos marrons do Undead (`u005`, `u009`, e invocadas) | blocos marrons; `u00D` isolado já lê claro | uma cor por função, como no passe 2: carvão, roxo, osso/gelo, oleado petróleo, ferrugem, cinza-campanha, cinza-chumbo |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
