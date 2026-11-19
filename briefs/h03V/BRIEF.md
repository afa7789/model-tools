# BRIEF h03V: Master Of Elements (Elemental)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot+staff_point`; nota: staff in the right hand; model STANDS ON TWO BOOTED LEGS (rock body, flame crown, halo ring), not floating on 
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Quatro gemas grandes no aro do halo: laranja, ciano, ocre e branca (os quatro elementos), e halo 1,5x  
  Veredito: manter, sobe: lendária de 1,43 u lê como figura escura pequena com um aro claro; halo 1,5x com gemas e ombros largos são necessários
- [M, impacto 3] Ombros de rocha 1,4x mais largos (o ícone desenha um golem maciço) e obelisco 1,2x com chama 2x  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): halo largo (aro aço-claro) em volta do obelisco-cabeça, com quatro gemas grandes dos elementos: laranja à frente, ciano atrás, ocre e branca nos lados; chama no topo do obelisco (peça de topo de lendária)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): rocha cinza-quente (corpo) / pedra clara (obelisco e ombros) / castanho (botas); topo claro = obelisco e halo; acentos = as quatro gemas, a chama do obelisco e a brasa da cabeça do cajado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): cajado grosso inclinado à frente na mão direita, com a cabeça acesa (brasa e chama) à frente e acima do halo; braço esquerdo pende ao lado; igual parado e andando
- Locomoção visível (pernas, rodas, asas): duas pernas de rocha com botas castanhas
