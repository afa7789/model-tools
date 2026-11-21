# BRIEF o004: Veteran Grunt (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `jump_chop+slice_horizontal`; nota: ONE hafted axe in right hand, left hand empty; horned helmet
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Chifres do elmo 1,5x em creme e faixa clara no topo do elmo (ícone); machado 1,5x à frente com fio creme  
  Veredito: manter: idem; chifres creme

## Par confundível
| `o002` ~ `o004` | iguais (verde + cinza) | `o002` capuz ferrugem; `o004` chifres creme |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): elmo de aço claro com dois chifres creme grossos (1,5x) e faixa creme da testa à nuca
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele verde um tom acima / saiote vinho / correias marrom-escuras; topo = elmo claro, chifres e faixa creme; acento = pomo dourado do cabo e olhos laranja; máscara do focinho em aço escuro (ferrugem fica só no o002)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): machado grande nivelado à frente nas duas mãos (direita atrás, no quadril; esquerda à frente), folha deitada com fio creme virada para dentro; tronco 4 graus
- Locomoção visível (pernas, rodas, asas): duas pernas largas, botas escuras
