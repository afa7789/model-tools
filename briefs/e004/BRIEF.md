# BRIEF e004: Amazon (Nightelf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `bow`; nota: great moon bow
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 3] Uma pluma grande 3x no lado do elmo, branca de ponta vermelha (ícone: "one large feather rising from the side")  
  Veredito: manter, sobe: isolado (VQA) ao lado de dois Footman: mesmo tamanho, vulto cinza-roxo; lendária sem nada que a separe
- [S, impacto 3] Arco lunar em crescente branco-azulado 2x mais grosso, empunhado à frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `e001` ~ `e003` ~ `e004` e o resto do Nightelf | 9 vultos iguais | uma cor de topo por unidade: `e001` capuz alto cinza-claro, `e003` rabo de cavalo azul, `e004` pluma branca e arco lunar claro; `n020` crescente de prata |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): Pluma grande branca de ponta carmim no topo do elmo (cruza o centro) + arco lunar branco-azulado 2x.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): Aço cinza / saiote castanho / capuz ameixa-carvão (era preto); topo: pluma branca; acento: ponta carmim; arco 0xCFE2F4.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): Papel nenhum: braços no descanso da família; arco deitado na mão esquerda (sem remodelar braços).
- Locomoção visível (pernas, rodas, asas): Pernas.
