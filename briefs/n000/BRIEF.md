# BRIEF n000: Infernal (Chaos)

## Na partida
- Altura: 1.65 u = ~36 pixels de jogo (~50 px a 720p). `UNIT_HEIGHT=1.65` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~5% da altura dele (num bípede de 2,7 m: 0.15 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `keyed_overhead`; nota: both fists overhead slam; immolation
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Espigões dos ombros 2x e em osso-creme (hoje lilás pequenos); cabeça em caveira clara de queixo quadrado  
  Veredito: mudar: o verde das faixas lê bem; os espigões lilás têm ~2 px e somem: creme + 2x confirmado; "caveira de queixo quadrado" não aparece de cima, cortar
- [M, impacto 2] Faixas verdes das rachaduras também no topo dos ombros e da cabeça (hoje em anéis laterais)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): espigões de osso-creme 2x nos ombros (dois por ombro) e um em cada antebraço; fendas verdes vivas em anel no topo dos ombros e da cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pedra oliva (topo um tom acima, partes baixas mais escuras, sem preto) / osso-creme nos espigões / acento = verde vivo das fendas (ombros, cabeça, cotovelos, pulsos, peito)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): brute: ombros em bola largos, cotovelos à frente, punhos enormes pendendo à frente dos joelhos; tronco 16 graus (clipe); sem arma
- Locomoção visível (pernas, rodas, asas): pernas grossas de pedra
