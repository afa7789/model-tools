# BRIEF builder_naga: Naga Tribal Builder (Naga)

## Na partida
- Altura: 1.50 u = ~33 pixels de jogo (~45 px a 720p). `UNIT_HEIGHT=1.5` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.16 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop_2h+stab_2h`; nota: murloc in diving helmet with a long hooked pole (boat hook); no shovel
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 2] Corpo de preto para verde-petróleo escuro; vigia ciano do escafandro 1,5x e uma segunda vigia no topo do capacete (vista de cima)  
  Veredito: manter
- [S, impacto 2] Croque (vara de gancho) 1,5x mais grosso, inclinado à frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): capacete de escafandro de latão com duas vigias ciano grandes (uma na frente, uma no topo, vista de cima); croque grosso de gancho de aço claro na mão direita
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário verde-petróleo escuro 0x1F4F49 e 0x173C39 (casaco, no lugar do preto) / secundário latão 0xB08A3C com cúpula verdete clara 0x6BA68A (capacete, o topo claro) e corda cáqui / terciário pele teal 0x4F7F80 (mãos, pés de nadadeira); croque de madeira com gancho de aço claro 0xB4BCC0; acento: vigias ciano 0x4FE0D8; sem azul, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle e walk da família, os braços balançam): a mão direita segura o croque inclinado à frente (gancho adiante e acima do punho, pé da haste para trás); a esquerda pende solta; tronco reto, corcunda nas costas
- Locomoção visível (pernas, rodas, asas): duas pernas de calça escura e pés de nadadeira teal
