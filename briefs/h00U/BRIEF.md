# BRIEF h00U: Bloodthirster (Elf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: hurls glaive
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Glaive como estrela de 4 pontas (ícone de Bouncing Glaives) 1,5x na mão, aberta para o lado, lâminas ciano-claras; tirar das costas  
  Veredito: manter: figura oliva escura sem arma visível; glaive em estrela na mão confirmado

Não fazer (cortado na revisão):
- Uma lente redonda clara grande num só olho da máscara (ícone): assimetria no rosto (cortar: detalhe com menos de 2 px de jogo (~0,09 u) na câmera de partida)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): glaive da skill: estrela de 4 pontas em cruz 1,5x, lâminas ciano-claras e cubo dourado, deitada (face para cima) no eixo do corpo, à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): azul-petróleo (casaco; ombros e braços um tom acima) / latão (máscara-elmo, braçais, botas) / turquesa (cinta e faixas); topo claro = elmo de latão e ombros; acento = estrela ciano-clara e elmo de latão; faixa lima no peito; sem preto (sai a haste preta)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): fwd: os dois braços dobrados à frente, as duas mãos na ponta de trás da estrela, uma ponta à frente e duas abertas para os lados; faixas da cinta voam para trás e equilibram a caixa; tronco ereto
- Locomoção visível (pernas, rodas, asas): pernas (botas de latão escuro, coxas petróleo)
