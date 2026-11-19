# BRIEF e00G: Visioneer (Nature)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `flail_sling`; nota: iron weight on a chain in right hand; hyena gnoll, no staff
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Peso de ferro virado bola de demolição 2x, laranja-brasa, erguida à altura do ombro na corrente (ícone de Destruct)  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

Não fazer (cortado na revisão):
- Pintas escuras nos ombros e no manto (ícone) (cortar: detalhe com menos de 2 px de jogo (~0,09 u) na câmera de partida)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): bola de demolição grande em laranja-brasa (topo amarelo-âmbar, cinta de ferro escuro), presa numa corrente grossa, erguida acima do ombro atrás da cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): lilás-pálido (pele do corpo e das pernas) / malva-rosado (capuz em pirâmide sobre a cabeça e os ombros) / verde-folha (manto de folha nas costas), tanga carvão e punhos de couro ocre; topo claro = bola âmbar; acento = laranja-brasa da bola no alto; sem azul, vermelho vivo ou preto chapado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): a mão direita segura a corrente à frente do ombro direito, com o cotovelo dobrado; a corrente passa por cima do ombro e a bola fica erguida atrás e acima da cabeça, apontando para trás e para cima; o braço esquerdo balança livre; tronco ereto
- Locomoção visível (pernas, rodas, asas): duas pernas digitígradas claras com faixas ocre nas canelas; cauda fina atrás
