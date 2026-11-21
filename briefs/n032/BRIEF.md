# BRIEF n032: Harpy Witch (Desert)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `harpy`; ataque `dual_chop`; nota: staff jab bolt; blind
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 3] Orbe do cajado 2x e cajado inclinado à frente; forro violeta na face de CIMA das asas  
  Veredito: manter: o roxo já a separa; orbe 2x e forro por cima confirmados
- [S, impacto 2] Crista violeta (ícone) no lugar da preta, igual à orbe  
  Veredito: manter

## Par confundível
| `n02W` ~ `n032` ~ `n034` | `n034` resolvido por cor; as outras duas marrom x roxo | `n02W` crista e borda da asa mostarda; `n032` forro violeta por cima |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): orbe rosa-magenta 2x no topo de um cajado grosso de osso inclinado à frente, adiante do bico; crista lilás, gola e face de cima das asas em violeta
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): corpo marrom-chocolate / asas violeta (coberteiras violeta escuro, pontas lilás claras) / cajado, bico e osso marfim; topo claro = crista lilás; acento saturado = orbe rosa-magenta; pés ocre escuro; sem preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família): cajado inclinado para a frente junto da mão esquerda, orbe adiante do bico; o cajado vai no osso do tronco (sem papel, o walk da família balançava o cajado); com o papel `caster`, trocar `STAFF_BONE` para `forearm.L`
- Locomoção visível (pernas, rodas, asas): pernas de ave e asas penduradas dos ombros, varridas para trás
