# BRIEF n027: Corrupted Annihilator (Corrupted)

## Na partida
- Altura: 1.82 u = ~40 pixels de jogo (~55 px a 720p). `UNIT_HEIGHT=1.82` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~5% da altura dele (num bípede de 2,7 m: 0.13 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `dual_chop`; nota: both branch arms overhead smash; cone impale
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Rosto de madeira em caveira clara (amarelo-madeira da paleta) com olhos verdes inclinados 1,5x; chapéu roxo deslocado para trás para o rosto aparecer de cima  
  Veredito: manter: não verificada na partida (só sheet)
- [M, impacto 2] Fenda vertical na testa (sobrancelha partida do ícone) como rasgo verde vivo no topo do chapéu: acento de lendária visto de cima  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): copa roxa larga recuada para as costas com rasgo verde vivo no topo (peça de topo e acento de lendária, sem ganhar altura: topo continua em 3,58 m) + rosto de caveira amarelo-madeira à frente, com fenda verde na testa e olhos verdes inclinados 1,5x
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): copa roxa 0x9A4A8E (maior superfície de cima) / tronco e braços umbra escuro 0x5E4632 no lugar do oliva / caveira amarelo-madeira; garras vinho-carvão; acento = verde do rasgo, dos olhos e da joia
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): brute: braços longos com as garras à frente dos joelhos, ombros pontudos largos; tronco inclinado pelo clipe
- Locomoção visível (pernas, rodas, asas): duas pernas grossas
