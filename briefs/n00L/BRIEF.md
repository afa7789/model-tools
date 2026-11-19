# BRIEF n00L: Blood Fiend (Chaos)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `punch+dual_chop+keyed_spike_gore`; nota: no held weapon: gloved fists, tall spike on helmet, boiler ball chained on back
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Mandíbula de presas em creme pintada na placa do peito (cabeça afundada no tronco, como no ícone) e peitoral 1,2x mais largo  
  Veredito: manter: peitoral bordô com ombreiras cinza lê; espigão do elmo não aparece a 22 px: 2x e creme confirmado
- [S, impacto 2] Espigão do elmo 2x mais grosso e em osso claro; bola-caldeira das costas com brasa laranja no topo (acento visto de cima)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): bola-caldeira cinza nas costas com brasa laranja no topo + espigão de osso claro no elmo; à frente, mandíbula de presas creme no peito e punhos enormes
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): bordô (peitoral) / carvão arroxeado (membros) / cinza-aço (tambores dos ombros, caldeira, canelas); topo claro = tambores cinza-claro e espigão osso; acento = brasa laranja no topo da caldeira; vermelho vivo só em faixas finas de cotovelo e joelho
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem arma; os dois punhos pendem à frente dos joelhos (cotovelo um pouco à frente, antebraço descendo para a frente); tronco largo curvado 16 graus pelo clipe, cabeça afundada no peito
- Locomoção visível (pernas, rodas, asas): duas pernas digitígradas com cascos, canela cinza
