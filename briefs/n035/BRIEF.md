# BRIEF n035: Monstrous Sandkin (Desert)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: heavy sand blast; sandshield
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Bico em gancho 1,5x creme projetado à frente e cabeça baixa entre os ombros (ícone)  
  Veredito: manter: não verificada na partida (só sheet)
- [S, impacto 2] Juba-arco creme 1,3x e fechada num meio anel sobre os ombros (lê como o redemoinho do ícone de Sandshield)  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): juba de penas 1,3x fechada num meio anel creme deitado sobre os ombros (redemoinho do Sandshield); bico creme em gancho 1,5x à frente, cabeça baixa entre os ombros. Par n030 (Sandkin): ele é laranja-castanho de bico amarelo, sem juba, esfera creme; este é escuro com anel creme e esfera laranja
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ameixa-escuro (corpo; saiu o marrom-terra) / creme (juba e bico: topo claro, maior superfície vista de cima) / ferro cinza-claro (ombreiras, algemas, corrente); penas violeta (saiu o índigo, perto do azul de time); acento = esfera de areia laranja e olhos laranja; carvão no lugar do preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): caster: mão direita aberta à frente com a esfera laranja sobre a palma, corrente pendendo do pulso; braço esquerdo solto balança; tronco reto; altura/escala não mudam (decisão do usuário)
- Locomoção visível (pernas, rodas, asas): pernas de ave com canela creme e garras
