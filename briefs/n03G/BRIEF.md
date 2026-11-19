# BRIEF n03G: Ironpaw Militia (Pandaren)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `stab_2h+chop_2h`; nota: rifle with a long bayonet held like a pike
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Fuzil-pique com baioneta 1,3x apontado à frente e para baixo (melee, alcance 60); orelhas atravessando o chapéu mantidas  
  Veredito: manter: idem; chapéu jade escuro sobe para impacto 2
- [S, impacto 1] Chapéu trançado em verde-jade escuro (ícone) no lugar do marrom  
  Veredito: manter

## Par confundível
| pandas de chapéu (`n03E`, `n03T`, `n03G`, `n03O`, `n03M`, builder) | seis discos laranja | `n03O` sem chapéu (decisão), `n03T` capuz ocre, `n03M` chapéu laqueado jade, `n03G` chapéu jade escuro; `n03E` e builder ficam de palha |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): chapéu cônico largo em verde-jade ESCURO (aba creme, ponteira de latão, orelhas atravessando) e fuzil-pique de baioneta clara 1,3x passando à frente do corpo.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): jade escuro do chapéu (primário visto de cima), colete castanho-vinho com faixa creme (secundário), braços e pernas cinza-ardósia (terciário); topo claro = aba creme, orelhas/cabeça de pelo claro e lâmina; acento saturado no alto = ponteira de latão.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): fwd: as duas mãos no fuzil-pique em guarda baixa, coronha atrás do quadril esquerdo, baioneta à frente e para baixo passando do corpo; tronco 4 graus.
- Locomoção visível (pernas, rodas, asas): pernas curtas e grossas, patas escuras.
