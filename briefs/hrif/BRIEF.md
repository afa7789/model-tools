# BRIEF hrif: Sniper (Human)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `shoot_2h`; nota: long rifle carried in the left hand beside the body, muzzle up ahead: two-hand shot
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Capuz-capa de camuflagem rasgada por cima do capacete e dos ombros (planta larga e irregular, sem o disco da aba)  
  Veredito: mudar: o fuzil já aparece como linha à frente e a capa marrom lê; capa rasgada M3 vira S2 (só alargar), fuzil 1,6x mantém
- [S, impacto 3] Fuzil 1,6x nivelado à frente com bipé dobrado; tirar os fuzis cruzados do peito  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## Par confundível
| `hfoo` ~ `hrif` ~ `h05C` | **já separam**: oliva/capacete, capa marrom, casaco ferrugem | só a arma: idle 1 nos três, com comprimentos diferentes |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): fuzil de precisão longo (2,8 m, equilibrado em volta do corpo: coronha 0,4 m para trás da capa, cano à frente; era 3,4 m e tirava o corpo do disco) NIVELADO, sem lâmina, com bipé dobrado claro sob o cano; em cima, capuz-capa de camuflagem marrom larga e irregular.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário marrom da capa (8A6440, topo claro B89868, tiras escuras 5E4530); secundário oliva do casaco (565F4F); terciário madeira/aço do fuzil; botas e luvas em carvão (34343B); acento = lanterna azul-clara acesa (4F8CFF) no alto das costas.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão esquerda no meio do fuzil, direita à frente na telha; fuzil nivelado na altura do peito apontando para a frente, coronha atrás do corpo; tronco do clipe (4 graus).
- Locomoção visível (pernas, rodas, asas): pernas (calça oliva, botas carvão) sob a barra do casaco.
