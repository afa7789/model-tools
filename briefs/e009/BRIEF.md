# BRIEF e009: Keeper of the Grove (Nature)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: biped skeleton (unit_anim.tsv said centaur): staff thrust; summon treants
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Galhada em osso-creme (hoje marrom) com cerca de 5 pontas por lado e manto de barra rasgada (ícone)  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): galhada larga em osso-creme no topo da cabeça (viga grossa e 5 pontas por lado), sobre um crânio de cervo creme.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário castanho (poncho de pelo, barra rasgada em farrapos escuros), secundário lavanda (pele, pernas), terciário osso-creme (galhada e crânio: o topo claro); acento = cogumelo verde vivo aceso na ponta do cajado, acima do ombro; cascos em ameixa escura.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado de cogumelo inclinado à frente e para o centro, com a cabeça verde acima do ombro; braço esquerdo pendurado (balança no walk); tronco ereto.
- Locomoção visível (pernas, rodas, asas): duas pernas de cervo lavanda com cascos escuros.
