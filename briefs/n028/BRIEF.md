# BRIEF n028: Furbolg Elder Shaman (Nature)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: totem staff; heal
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Tirar o chapéu de palha: cabeça nua com listras escuras de tigre no dorso e ombros e colar de pelo denteado nas bochechas (ícone)  
  Veredito: manter: idem; tirar o chapéu é o conserto
- [S, impacto 2] Totem do cajado 1,5x com rosto esculpido claro  
  Veredito: manter

## Par confundível
| `n026` ~ `n028` | idênticos | `n028` sem chapéu, cabeça listrada |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cabeça nua e dorso laranja com listras escuras de tigre (sem chapéu), e um cajado-totem grande de rosto claro à frente.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário laranja-âmbar (pelo: a maior superfície vista de cima), secundário ameixa escura (listras no crânio, no dorso e nos ombros, ponta da cauda), terciário creme (peito, focinho, colar de pelo denteado nas bochechas, rosto do totem: o claro no alto); acento = duas penas turquesa vivas no topo do totem; braçais ocre, faixas creme nas canelas, pés laranja escuro.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado-totem inclinado à frente (bloco grande de rosto claro acima do ombro, penas turquesa na ponta); braço esquerdo pendurado com garras (balança no walk); urso curvado, focinho à frente.
- Locomoção visível (pernas, rodas, asas): duas pernas curtas de urso com faixas creme; cauda listrada atrás.
