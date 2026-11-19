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
- Peça de identidade (uma, grande, no topo ou à frente): fileira de 4 barbatanas dorsais altas em teal vivo nas costas (no meio: aparece dos dois lados) e gaff grosso de gancho claro apontado à frente; máscara de crânio cor de osso
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário petróleo-escuro 0x1F3E46 e 0x2C535C (corpo, no lugar do preto) / secundário teal vivo 0x2FA898 (capa, punho enfaixado) com barbatanas 0x25D8C0 / terciário osso 0xD2B888 (máscara de crânio, o topo claro); haste marrom 0x8A6A3A e gancho claro 0xB8C8C8 com ponta creme; acento: barbatanas teal e joias turquesa 0x2BE0CC; sem azul, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): os dois punhos à frente do peito: a direita segura o gaff inclinado à frente (gancho adiante e acima, cabo para trás), a esquerda leva o punho enfaixado grande adiante; tronco inclinado à frente, sem agachar
- Locomoção visível (pernas, rodas, asas): pernas dobradas de murloc, pés palmados escuros
