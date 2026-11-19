# BRIEF h05C: Marksman (Human)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `shoot_2h`; nota: scoped bolt-action rifle, two hands, lantern on belt
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Fuzil 1,5x nivelado à frente, com luneta âmbar grande em cima (o mais longo da raça: alcance 800)  
  Veredito: manter: casaco ferrugem separa bem; fuzil nivelado confirma

## Par confundível
| `hfoo` ~ `hrif` ~ `h05C` | **já separam**: oliva/capacete, capa marrom, casaco ferrugem | só a arma: idle 1 nos três, com comprimentos diferentes |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): o fuzil mais longo da raça (3,06 m, equilibrado em volta do corpo; era 4,26 m, tirava o corpo do disco e passava de 0,8 x profundidade <= altura) NIVELADO, coronha em cunha mais grossa que o cano, com luneta âmbar grande em cima, à frente do capacete.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário ferrugem do casaco (7A4A38, ombros 96604A); secundário cáqui-oliva de capacete (topo claro A9A76C) e calça; terciário madeira + aço claro do fuzil (boca escura); acento = luneta âmbar (FFAA1E) com anéis de latão.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita atrás no punho, esquerda à frente sob a telha; fuzil nivelado no peito, coronha recuada para trás do corpo; tronco do clipe (4 graus).
- Locomoção visível (pernas, rodas, asas): pernas (calça cáqui, botas marrons).
