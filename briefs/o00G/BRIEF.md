# BRIEF o00G: Blood Shaman (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: skull staff point; blessing
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Estandarte do cajado 1,5x em vermelho-sangue e faixa diagonal larga (ícone); tampa vermelha do caldeirão mantida como disco visto de cima  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): estandarte vermelho-sangue pendendo em cunha de uma travessa dourada, no alto do cajado
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele verde viva com ombros um tom acima / faixa diagonal larga vermelho-sangue / caldeirão carvão-vinho com aro dourado e tampa vermelha; topo = calota e máscara creme; acento = vermelho-sangue e dourado do estandarte; calça carvão, botas castanho-escuras
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): cajado grosso inclinado à frente na mão direita (antebraço dobrado para a frente), mão esquerda pendendo; sem mão livre erguida
- Locomoção visível (pernas, rodas, asas): duas pernas curtas e grossas
