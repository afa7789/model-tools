# BRIEF n024: Adamant Golem (Mech)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `keyed_overhead+keyed_sweep`; nota: huge fists, horned helmet, no weapon
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Chifres 1,5x em branco e aro-coroa dourado no topo do elmo; faixas douradas 1,3x mais largas nos ombros  
  Veredito: manter: idem; chifres brancos + coroa
- [M, impacto 2] Olhos vermelhos 2x e uma gema laranja grande no topo das costas (acento de lendária visto de cima)  
  Veredito: mudar: só a gema laranja no topo das costas; olhos cortados

## Par confundível
| `n01X` ~ `n024` | iguais (cinza-azulado + dourado) | `n01X` fornalha acesa e chaminé; `n024` chifres brancos e coroa |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): elmo com dois chifres brancos grossos de touro (abrem para os lados e curvam para a frente) e aro-coroa dourado no topo; acento de lendária: gema laranja engastada em ouro no topo das costas
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): aço claro azulado dessaturado (barril, membros) / dourado (coroa, faixas dos ombros, aros, manilhas) / branco-marfim (chifres); topo claro = chifres, elmo e ombreiras em aço claro; pés em aço escuro; acento = gema laranja-avermelhada no topo das costas
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem arma; os dois punhos enormes pendem à frente dos joelhos (cotovelo à frente, antebraço descendo para a frente); tronco-barril inclinado 16 graus pelo clipe
- Locomoção visível (pernas, rodas, asas): duas pernas grossas de aço com faixa dourada na canela
