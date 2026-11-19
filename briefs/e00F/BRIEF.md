# BRIEF e00F: Mountain Giant (Nature)

## Na partida
- Altura: 1.55 u = ~34 pixels de jogo (~46 px a 720p). `UNIT_HEIGHT=1.55` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.16 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `keyed_overhead+keyed_sweep`; nota: no club; bare stone fists, massive arms
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Placa de musgo também no topo chato da cabeça (ícone) e cabeça em pedra mais clara  
  Veredito: manter: cinza com copa verde lê; musgo no topo ok

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): três pedregulhos no alto com copa de musgo: os dois ombros enormes em verde-musgo e, entre eles, a cabeça de pedra clara com placa de musgo lima-viva no topo chato; à frente, dois punhos de pedra clara maiores que a cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pedra cinza-quente (tronco, braços, canelas) / pedra escura castanha (antebraços, coxas, quadril) / verde-musgo (copas dos ombros, cinta, mancha do peito); topo claro = cabeça e punhos em pedra creme-clara; acento = musgo lima-vivo no topo da cabeça e na gola; sem azul, vermelho ou preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem arma; os dois punhos de pedra pendem à frente dos joelhos (cotovelo um pouco à frente, antebraço descendo para a frente); tronco largo curvado 16 graus pelo clipe
- Locomoção visível (pernas, rodas, asas): duas pernas grossas de pedra (coxa escura, canela clara) com pés de raiz de três dedos
