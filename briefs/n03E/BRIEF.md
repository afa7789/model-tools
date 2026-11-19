# BRIEF n03E: Sagepaw Monk (Pandaren)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `staff_point+cast_shoot`; nota: red staff with a disc head in one hand
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Disco da cabeça do cajado virado espiral dourada 1,5x (ícone de Heal Spray), no alto  
  Veredito: manter
- [M, impacto 1] Dois bigodes brancos longos até o peito e cachecol vermelho de vinho  
  Veredito: mudar: só o cachecol vinho; bigodes cortados

## Par confundível
| pandas de chapéu (`n03E`, `n03T`, `n03G`, `n03O`, `n03M`, builder) | seis discos laranja | `n03O` sem chapéu (decisão), `n03T` capuz ocre, `n03M` chapéu laqueado jade, `n03G` chapéu jade escuro; `n03E` e builder ficam de palha |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cabeça do cajado em espiral dourada 1,5x (disco dourado saturado virado para cima), à frente do chapéu, perto do eixo do corpo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): túnica carvão-quente / capa-cachecol vinho larga nos ombros / dourado; chapéu de palha claro no topo com botão vinho; acento = espiral dourada; sem vermelho vivo, preto virou carvão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão esquerda segura o cajado grosso inclinado à frente (cabo passa para trás do corpo); mão direita pende; tronco reto (caster)
- Locomoção visível (pernas, rodas, asas): pernas largas de túnica com barra dourada e botas carvão
