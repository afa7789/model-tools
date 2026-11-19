# BRIEF h074: Holy Warrior (Human)

## Na partida
- Altura: 1.01 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1.01` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop_2h+slice_2h+spin_2h`; nota: two-hand greatsword held point-down; roster-v6a model has NO wings (plain armoured knight on foot)
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Halo: aro dourado vivo horizontal acima da cabeça (anel em planta), no lugar de capa ou asas  
  Veredito: manter, sobe: isolado (VQA) ao lado de dois Footman: mesmo tamanho, mesmo cinza-oliva; só a aura dourada no chão o distingue. Halo e tabardo branco-dourado são obrigatórios
- [S, impacto 3] Tabardo branco-dourado no lugar do oliva e montante 1,4x apoiado no ombro  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): halo: aro dourado vivo horizontal acima da cabeça (tubo >= 0,3 m); segundo: montante 1,4x no ombro
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): branco-osso (tabardo) / dourado (halo, barra e cruz do tabardo, ombreira) / aço claro (armadura, lâmina); topo claro = halo e ombreiras; acento = dourado vivo do halo; sem oliva, sem preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão esquerda segura o montante apoiado no ombro esquerdo (a mão da arma do modelo original), lâmina apontando para trás e para cima a 56 graus; braço direito livre balança; tronco reto
- Locomoção visível (pernas, rodas, asas): duas pernas com perneiras claras e botas
