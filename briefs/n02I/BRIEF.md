# BRIEF n02I: Angry Hrimthrusa (Northern)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: hurls crystal spear
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Presas 1,5x e faixa de óculos âmbar viva na máscara (ícone); pontas das três lanças de gelo 1,5x em ciano vivo, abertas em leque  
  Veredito: mudar: só as pontas ciano das lanças em leque; presas e óculos cortados
- [M, impacto 1] Mochila dourada reduzida; as três lanças saem de uma aljava alta  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): leque de três lanças de cristal ciano acima da cabeça, saindo de uma aljava alta nas costas (peça de topo da lendária), mais a lança de cristal larga nivelada à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): casaco vinho-ameixa (primário); ombreiras douradas nos dois ombros e cabeça salmão (topo claro); botas castanhas escuras; acento: cristal ciano vivo no leque do topo e na lâmina da lança
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos na lança de cabo dourado (esquerda atrás junto ao quadril, direita à frente da barriga); a lâmina de cristal aponta para a frente, o pomo dourado passa para trás do corpo; tronco quase reto
- Locomoção visível (pernas, rodas, asas): duas pernas grossas de botas castanhas
