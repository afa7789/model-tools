# BRIEF n00B: Zombie (Undead)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: limp arm slap
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Pele de creme para verde-acinzentado (ícone) com faixas creme; cabeça projetada à frente do tronco  
  Veredito: manter: creme liso lê como esqueleto; verde-acinzentado confirmado
- [S, impacto 2] Pá arrastada atrás do corpo (dá direção em planta) e frasco verde subido para o peito  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): pá arrastada atrás do corpo (lâmina clara no chão, dá a direção) e cabeça enfaixada projetada à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário pele verde-acinzentada, secundário ferrugem (túnica e calça), terciário creme (faixas na cabeça, ombros e antebraços); topo = faixa creme do crânio; acento = frasco verde vivo no peito; luvas e bota marrom-carvão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): punhos pesados pendendo à frente dos joelhos, ombros largos, corcunda; a mão direita arrasta a pá para trás
- Locomoção visível (pernas, rodas, asas): pernas magras, calça ferrugem, uma bota e um pé descalço
