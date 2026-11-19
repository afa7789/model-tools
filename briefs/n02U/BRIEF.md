# BRIEF n02U: Razormane (Desert)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: model is an upright boar-man with a club (unit_anim.tsv said quadruped)
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Leque de espinhos das costas 1,5x e mais denso, da nuca à cintura (skills Bristleback e Razorspray)  
  Veredito: manter: não verificada na partida (só sheet)
- [S, impacto 2] Presas 2x em creme e disco do focinho claro (traço principal do ícone); couro em laranja-ferrugem  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): leque de espinhos claros sobre juba vinho, da nuca à cintura (1,5x, três por fileira); segundo: clava de cabeça grossa com cintas claras deitada no ombro, e presas 2x em creme
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): laranja-ferrugem (couro) / vinho (juba) / creme-osso (espinhos, presas, focinho, barriga); pernas ferrugem escuro, cascos marrom-escuro; acento = faixa amarela da testa; sem areia, sem preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura a clava à frente do ombro direito, cabeça da clava para trás e para cima (55 graus); braço esquerdo pende e balança; tronco reto, cabeça à frente
- Locomoção visível (pernas, rodas, asas): duas pernas grossas com cascos
