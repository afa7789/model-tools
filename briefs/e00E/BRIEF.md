# BRIEF e00E: Twins (Chaos)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+cast_shoot`; nota: one figure per GLB; the sim spawns two units (n02L Twin Smiley: slim smiling mask hugging a ledger; n02K Twin Weeper: fat frowning mask carrying a valve wheel)
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Capuz e manto em vinho-escuro no lugar do preto chapado; máscara creme mantida; livro-razão creme 1,5x abraçado à frente  
  Veredito: manter, sobe: as duas figuras são manchas pretas sem leitura interna; vinho + livro creme é obrigatório
- [M, impacto 2] Corpo mais alto e fino (pernas 1,15x) para o Smiley; diferença de planta em relação ao Weeper baixo e gordo  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): livro-razão creme 1,5x e gordo (0,84 x 0,82 x 0,42 m) à frente do peito, deitado 30 graus, lombada vinho embaixo e fecho âmbar; peça de topo da lendária: nimbo de chapa âmbar atrás da cabeça, deitado 45 graus (dentro da altura atual)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): vinho-escuro (capuz, manto, corpo) / topo do capuz, manto e braços um tom acima / livro creme com folhas creme-claras; máscara creme sorridente, boca vermelha pequena; acento próprio = âmbar do nimbo e do fecho; pés e sola vinho bem escuro; nenhum preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): stealth: os dois braços parados segurando o livro por baixo, um de cada lado; tronco 12 graus (clipe); o livro fica no antebraço esquerdo (golpeia no `chop`), a mão direita conjura no `cast_shoot`
- Locomoção visível (pernas, rodas, asas): duas pernas finas e longas (1,15x: quadril 0,86 -> 0,99 m), tronco mais curto; criança alta e fina dentro da mesma altura (TOP 2,72)
