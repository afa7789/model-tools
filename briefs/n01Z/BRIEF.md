# BRIEF n01Z: Assassin (Nightelf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab+slice_horizontal`; nota: ONE long slim blade in right hand, left hand empty
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Lâmina única longa 1,5x apontada à frente com fio azul-claro (ícone de Feedback); postura agachada  
  Veredito: mudar: agachar reduz a altura e piora: lâmina longa à frente sem agachar

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): Lâmina única longa e larga à frente, fio azul-claro; cor de topo: capuz âmbar.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): Armadura verde-folha / capa verde-escura / malha carvão (era preto); topo: capuz âmbar 0xE0A93A; lâmina 0xA6E2FA.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): Stealth sem agachar: mão direita recolhida com a lâmina apontada à frente quase no centro; mão esquerda vazia; bainha vazia para trás equilibra o disco; tronco ereto (o clipe inclina 12 graus).
- Locomoção visível (pernas, rodas, asas): Pernas.
