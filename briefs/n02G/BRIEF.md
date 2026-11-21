# BRIEF n02G: Forest Troll Trapper (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: spear on back, coiled rope/net in right hand, skull at belt; no gun
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Pano de cabeça com cachecol pontudo longo 2x em laranja-queimado caindo para trás (ícone) e rede aberta creme jogada sobre o ombro/costas  
  Veredito: manter, sobe: isolado (VQA): troll pequeno verde-escuro com vermelho, do tamanho do Footman; cachecol longo e rede são o que falta
- [S, impacto 2] Lança na mão, 1,5x, apontada à frente (alcance 550); caveira do cinto 1,5x  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): pano de cabeça laranja-queimado grande, com nó no alto e a ponta longa caindo para trás (peça de topo da lendária, no centro: lê dos dois lados)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele verde-acinzentada / capa petróleo / rede creme sobre ombros e costas; topo = pano laranja e máscara de osso; acento = laranja do pano e da amarra da lança; folha da lança em aço claro
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos na lança grossa, nivelada à frente (esquerda atrás, direita à frente), cabo passando atrás do quadril; tronco 4 graus (idle_fwd)
- Locomoção visível (pernas, rodas, asas): duas pernas longas de troll, descalço
