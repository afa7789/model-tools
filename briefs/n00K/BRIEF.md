# BRIEF n00K: Murloc Assassin (Naga)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+cast_shoot`; nota: long gaff hook pole in right hand, heavily bandaged big left fist, skull mask; no daggers
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Fileira de barbatana dorsal teal em 4 espinhos altos nas costas (ícone); corpo de preto para petróleo-escuro  
  Veredito: manter: não verificada na partida (só sheet)
- [S, impacto 2] Gancho de arpão 1,5x mais grosso, com a ponta clara, inclinado à frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): 
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): 
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): 
- Locomoção visível (pernas, rodas, asas): 
