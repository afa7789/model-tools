# BRIEF n00J: Murloc Champion (Naga)

## Na partida
- Altura: 0.78 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.78` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.31 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `jump_chop+stab`; nota: big stone sledgehammer in one hand (no trident)
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Corpo de azul vivo para violeta-índigo (ícone, cor das pintas do modelo); pintas e espinhos mantidos  
  Veredito: manter: não verificada na partida (só sheet)
- [S, impacto 1] Três espinhos da cabeça 1,3x e marreta 1,3x  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): marreta grande de pedra cinza-clara deitada no ombro direito, a cabeça de pedra alta atrás da cabeça; três espinhos aqua grossos no alto do crânio; corpo violeta
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário violeta-índigo 0x6A3FB0 e 0x7B4CC4 (corpo e pernas, no lugar do azul vivo) / secundário violeta claro 0x9A6EE0 (crânio, o topo claro) / terciário pedra cinza-clara 0xA9ABAF com cabo marrom; acento: espinhos aqua 0x3CF0B4 no alto da cabeça e nas costas; barriga aqua pálida; sem azul, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): a mão direita fechada à frente do ombro segura o cabo; a marreta deita no ombro direito e aponta para trás e para cima; a esquerda pende e balança; tronco de sapo curvado, sem inclinação a mais
- Locomoção visível (pernas, rodas, asas): pernas de rã abertas, joelhos à frente, pés palmados
