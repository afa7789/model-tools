# BRIEF builder_elemental: Elemental Golem Builder (Elemental)

## Na partida
- Altura: 1.50 u = ~33 pixels de jogo (~45 px a 720p). `UNIT_HEIGHT=1.5` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.16 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `tool_pickaxe`; nota: pick in the right hand, stone slab in the left; squat rock golem
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 2] Fenda laranja viva do peito estendida por cima da cabeça e dos ombros (ícone: costura rachada brilhando); laje de pedra carregada deitada no ombro, sobrando para trás  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)
- [S, impacto 2] Picareta 1,5x com cabeça clara, empunhada à frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): fenda de brasa laranja viva que sobe do peito por cima da cabeça e dos ombros; laje de pedra clara deitada no ombro esquerdo, sobrando para trás; picareta com cabeça de aço claro empunhada à frente na mão direita
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): barro terracota (corpo) / pedra clara (cabeça e ombros), laje em pedra bege / castanho-escuro (pernas e pés); topo claro = cabeça de pedra; acento = fenda de brasa laranja na cabeça, nos ombros e no peito; cabeça da picareta em aço claro
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): construtor (sem papel de combate; idle e walk comuns da família): a mão direita leva a picareta à frente e acima, com a cabeça de aço deitada; o braço esquerdo segura por baixo a laje deitada no ombro (laje e braço esquerdo não balançam; o braço da picareta balança ao andar)
- Locomoção visível (pernas, rodas, asas): duas pernas curtas e grossas de barro
