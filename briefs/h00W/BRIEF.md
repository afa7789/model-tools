# BRIEF h00W: Wizard (Elf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: fire staff; bombardment channel
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Gola alta aberta em leque 1,5x com forro laranja-dourado atrás da cúpula (ícone)  
  Veredito: manter: cúpula branca lê; como lendária tem o mesmo tamanho da Sorceress: gola em leque necessária
- [M, impacto 2] Cajado alto com orbe ciano na mão direita (a nota de anim fala em "fire staff"; o modelo não mostra cajado)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): gola alta aberta em leque atrás e em volta da cúpula de vidro, mais larga que os ombros, branca por fora e com forro laranja-dourado por dentro (peça de topo da lendária)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casaco branco-gelo (primário), latão do cajado e do aparelho da mão esquerda (secundário), botas e alças petróleo (terciário, base escura); cúpula de vidro ciano-clara; acento saturado próprio = forro laranja-dourado da gola, no topo; orbe ciano no cajado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado de latão inclinado à frente (ponta de baixo atrás, orbe ciano à frente e acima do ombro); mão esquerda baixa à frente com uma esfera de latão; tronco ereto
- Locomoção visível (pernas, rodas, asas): duas pernas com botas escuras sob as abas do casaco
