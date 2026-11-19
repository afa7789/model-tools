# BRIEF n030: Sandkin (Desert)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: hurls sand blast; sand cloud
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Bico de águia amarelo 1,5x, projetado à frente do peito, e sobrancelha pesada (ícone)  
  Veredito: manter: laranja-marrom lê; bico 1,5x ok
- [M, impacto 2] Mão direita erguida com esfera de areia clara (ícone de Sandcloud mostra o sopro saindo da cabeça/mão)  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): bico de águia amarelo-laranja 1,5x projetado à frente do peito sob a sobrancelha pesada escura; esfera de areia creme-clara sobre a mão direita à frente. Par n035 (Monstrous Sandkin): ele é ameixa-escuro com juba em meio anel creme e esfera laranja; este é laranja-castanho sem juba
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): laranja-castanho (corpo, maior superfície vista de cima) / castanho escuro (costas, ombros) / creme (peito, face, canelas); crista e penas violeta; claro = esfera creme-clara; acento = bico amarelo-laranja; carvão-marrom nas garras no lugar do preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): caster: mão direita aberta à frente do peito com a esfera pairando sobre a palma (abaixo do bico, perto do centro: lê dos dois lados); braço esquerdo solto balança; tronco reto
- Locomoção visível (pernas, rodas, asas): pernas de ave com canela creme e garras
