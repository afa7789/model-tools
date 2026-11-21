# BRIEF e007: Druid (Nightelf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: staff bolt; entangling roots
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Túnica de marrom para ameixa-escuro da raça; pelerine creme 1,3x nos ombros  
  Veredito: manter: o crescente lilás do cajado e o orbe roxo já leem: é o modelo para a raça
- [S, impacto 2] Crescente lilás do cajado 2x, vivo, com o cajado inclinado à frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): Crescente lilás vivo 2x na ponta do cajado, no alto e à frente (plano do perfil, grosso em x).
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): Túnica ameixa-escuro / saia musgo / barba verde; topo: pelerine creme quente 1,3x; acento: crescente 0xB57CFF.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): Caster: cajado na mão esquerda inclinado à frente, pé do cajado atrás do corpo; braço direito livre; tronco ereto.
- Locomoção visível (pernas, rodas, asas): Pernas.
