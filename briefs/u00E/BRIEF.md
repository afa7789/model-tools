# BRIEF u00E: Lich Ghoul (Invocadas, variantes e perks)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `claw_rake+dual_slice+dual_stab`; nota: very long white talons on both arms, hunched, feathered cloak, green orb in chest
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Reservatório de vidro verde vivo também entre as omoplatas (o do peito não aparece de cima) e garras brancas 1,3x  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): o reservatório de vidro verde vivo de pé entre as omoplatas, por cima do manto castanho; garras brancas longas nas duas mãos
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): manto e luvas de pele castanha (primário) / osso creme de crânio, braços e pernas (secundário) / garras brancas (terciário); aro e tampa de latão no reservatório; acento: o verde vivo do reservatório (e dos olhos)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): os dois antebraços de pele com garras brancas pendem à frente dos joelhos, garras apontando para a frente e para baixo; sem arma; tronco curvado para a frente
- Locomoção visível (pernas, rodas, asas): duas pernas finas de osso dobradas, com botas escuras, e os braços longos apoiados à frente
