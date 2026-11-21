# BRIEF o009: Wyvern Rider (Orc)

## Na partida
- Altura: 0.63 u = ~14 pixels de jogo (~19 px a 720p). `UNIT_HEIGHT=0.63` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~14% da altura dele (num bípede de 2,7 m: 0.39 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `mounted_flyer`; ataque `shoot`; nota: goblin rider with bayonet rifle on a winged lion mount (no spear)
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 2] Trocar o fuzil por lança com ponta lima envenenada (ícone de Poisoned Spears), apontada à frente  
  Veredito: manter: wyvern marrom-avermelhado lê; arma irrelevante a esta escala: rebaixar a troca de fuzil para impacto 1
- [S, impacto 1] Crânio-elmo do cavaleiro 1,3x com tufo (ícone)  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): asas de morcego marrom-ferrugem abertas (a maior superfície vista de cima) e o crânio-elmo creme 1,3x com tufo do cavaleiro, no eixo; lança de arremesso com ponta lima à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): leão areia 0xC99A5B com juba 0x4A2A1A / membranas ferrugem 0x9A4A24 e 0x6E2C1A (um pouco mais claras e menos vermelhas que antes) / cavaleiro verde 0x5BAA3C; topo claro: crânio-elmo e tufo creme 0xE8DDC8; acento: ponta da lança em lima envenenada 0xA8FF2A; garras em vinho escuro 0x4A2E2A (era quase preto)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): rider (braços parados como modelados): mão direita erguida segura a lança nivelada à frente, por cima da cabeça do leão; mão esquerda na juba
- Locomoção visível (pernas, rodas, asas): duas asas de morcego que batem, quatro patas pendentes, cauda com ferrão
