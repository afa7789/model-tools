# BRIEF e00F_tree: Mountain Giant (tree) (Invocadas, variantes e perks)

## Na partida
- Altura: 1.26 u = ~28 pixels de jogo (~38 px a 720p). `UNIT_HEIGHT=1.26` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~7% da altura dele (num bípede de 2,7 m: 0.19 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_diagonal`; nota: Grab Tree variant of e00F: tree club in the right hand; shown while treeHits>0
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Copa da árvore-porrete em verde mais claro que o musgo dos ombros  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): árvore arrancada usada de porrete: tronco grosso deitado no ombro direito, copa verde-clara atrás e acima da cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pedra quente clara (primário), musgo verde médio nos ombros e na cintura (secundário), tronco marrom (terciário); cabeça de pedra clara com placa de musgo lima no topo; copa da árvore em verde mais claro que o musgo dos ombros; antebraços e coxas em pedra escura
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): papel shoulder: punho direito erguido à frente do ombro segura o pé do tronco; o tronco deita no pedregulho do ombro direito e aponta para trás e para cima, com a copa atrás da cabeça; o braço esquerdo pende com o punho à frente do joelho e balança ao andar; tronco ereto
- Locomoção visível (pernas, rodas, asas): duas pernas de pedra com pés largos
