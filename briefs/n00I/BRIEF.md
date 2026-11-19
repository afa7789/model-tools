# BRIEF n00I: Murloc Warrior (Naga)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop`; nota: stone mallet in one hand (no spear, no buckler), frog-legged murloc
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)

Não fazer (cortado na revisão):
- Malho de pedra 1,3x, erguido ao ombro; fileira de dentes creme na boca aberta (ícone) (sem mudança: lima/amarelo: o mais legível do Naga)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): malho de pedra cinza deitado no ombro direito, com a cabeça de pedra alta, atrás do crânio (no meio: aparece dos dois lados); corpo lima e crânio amarelo-oliva mantidos
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário verde/lima 0x11A75C e 0x8DBF1E (corpo e pernas) / secundário amarelo-oliva 0xA9A31A (crânio, o topo claro) / terciário pedra cinza 0x7C7D82 com cabo marrom 0x6B4428; acento: olhos ciano 0x3FE6F0 e barbatanas lima-claras 0xC4E63A; sem azul, vermelho ou preto em área grande (paleta não mudou)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): a mão direita fechada à frente do ombro segura o cabo; o malho deita no ombro direito e aponta para trás, para cima e para o meio; a esquerda pende e balança; tronco de sapo curvado, sem inclinação a mais
- Locomoção visível (pernas, rodas, asas): pernas de rã abertas, joelhos à frente, pés palmados
