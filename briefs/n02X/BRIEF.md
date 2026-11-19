# BRIEF n02X: Ogre (Desert)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+stab`; nota: long valve-wheel wrench/mace in the right hand only, left hand empty; gas mask
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Capuz pontudo com gola-capa em ferrugem escuro, óculos quadrados e máscara de focinho (ícone): hoje a cabeça é um caroço nu da cor do corpo  
  Veredito: manter: não verificada na partida (só sheet)
- [S, impacto 2] Chave de volante 1,4x, apoiada no ombro e apontando para trás  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): capuz pontudo com gola-capa ferrugem escuro sobre os ombros, óculos quadrados de lente âmbar e focinho de máscara creme à frente; chave de volante 1,4x deitada no ombro. Par n02Y (Ogre Lord): ele tem duas cabeças creme, gola clara, escudo e marreta; este tem uma cabeça de capuz escuro
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ferrugem escuro (capuz e gola-capa, maior superfície vista de cima) / pele laranja-cobre / calça e botas marrom-escuras; claro = focinho creme e chave de aço clara; acento = lentes âmbar; carvão no lugar do preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): shoulder: mão direita segura o cabo à frente do ombro direito, a chave deita no ombro e aponta para trás e para cima (50 graus), volante na ponta; mão esquerda vazia balança; tronco reto
- Locomoção visível (pernas, rodas, asas): pernas grossas de bota
