# BRIEF o003: Shaman (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `staff_point`; nota: totem staff thrust; blessing
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Totem de caveira do cajado 1,3x e duas presas curtas na máscara (ícone)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cajado com totem de caveira 1,3x (gola de penas e chama laranja), inclinado à frente; máscara de crânio com bico e duas presas grossas
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele verde / saia e manto de couro marrom-claro / osso creme (máscara e totem, topo claro); laranja vivo na gola e na ponta do totem (acento no alto); botas marrom-escuras
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado inclinado à frente e para cima, totem à frente do ombro; mão esquerda pende e balança; tronco reto (caster)
- Locomoção visível (pernas, rodas, asas): pernas grossas com botas largas, saia que acompanha as coxas
