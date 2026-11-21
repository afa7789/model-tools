# BRIEF u004: Ghoul (Invocadas, variantes e perks)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `claw_rake+dual_slice`; nota: long claws on both oversized hands, hunched knuckle-walker
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Focinheira escura sobre a boca (ícone) e fileira de vértebras escuras no dorso arqueado (visto de cima)  
  Veredito: mudar: só as vértebras escuras no dorso; focinheira cortada

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): a fileira de vértebras escuras (castanho-escuro) ao longo do dorso arqueado, da nuca ao cós, sobre a pele clara
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele verde-acinzentada pálida (primário, mais clara no crânio e na corcunda) / calça verde-oliva escura (secundário) / vértebras e garras castanho-escuro (terciário); placa de aço cinza no antebraço direito; acento: olhos verdes vivos na cabeça
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): as duas mãos grandes com garras pendem à frente dos joelhos, quase no chão (anda sobre os nós dos dedos); sem arma; tronco curvado para a frente
- Locomoção visível (pernas, rodas, asas): duas pernas curtas dobradas, de calça escura, e os braços longos apoiados à frente
