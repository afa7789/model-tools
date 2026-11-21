# BRIEF o005: Axemaster (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop`; nota: short haft/club in right hand, black gold-trimmed shield in left
- Papel: **shield** -> colunas idle/walk de data/unit_anim.tsv = `idle_shield` / `walk_shield`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Machado grande de duas lâminas 1,6x na mão direita, fio claro (o nome é Axemaster e os dois ícones de skill mostram machado; o modelo segura um cabo curto)  
  Veredito: manter: não verificada na partida (só sheet)
- [S, impacto 2] Paleta em três: pele lima, couro ferrugem, aço; tirar o preto do escudo e o laranja vivo do tronco  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): machado grande de duas lâminas 1,6x (1,3 m de envergadura) com fio claro, na mão direita, inclinado para a frente com a cabeça à altura do peito/ombro (o escudo redondo de couro claro com umbo creme é a peça do papel, à frente e à esquerda)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele lima 0xBFD21C / couro ferrugem 0x7A4A28, 0x9A5E34, saiote 0x8A4426 (era laranja vivo) / aço 0x8E9298 e 0x767A86; topo claro: copa do elmo 0xBEC2C8 e chifres creme; fio do machado 0xE4E6EA; face do escudo 0xB4683A com umbo creme; acento: crista dourada 0xE8B030 no elmo e ponteira dourada do machado; sem preto (correias 0x4A3228); pés em couro escuro
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): shield: braço esquerdo dobrado à frente com o escudo redondo diante do corpo, alto e deitado (face para a frente e para cima); mão direita segura o machado ao lado do escudo, cabo inclinado 45 graus para a frente; tronco 6 graus (clipe)
- Locomoção visível (pernas, rodas, asas): duas pernas grossas de pele lima sob o saiote
