# BRIEF n01O: Troll Trapper (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: two cleavers, one in each hand; no net launcher or gun
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Boleadeira/rede com três pesos pendurada na mão esquerda (skill Ensnare); crista alta em faixas creme e vermelho (ícone)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): crista alta e larga no centro da cabeça, em faixas creme e carmim
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele roxa / colete petróleo (o marinho lia azul de time) / ombreiras lilás-acinzentadas com friso dourado; topo = crista creme e carmim; acento = carmim da crista e faixa laranja na cintura; braçadeiras carvão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): um cutelo em cada punho, nivelados à frente com a lâmina deitada e o gume claro por fora; boleadeira de três pesos creme pendurada do punho esquerdo; tronco 4 graus
- Locomoção visível (pernas, rodas, asas): duas pernas, canelas enfaixadas
