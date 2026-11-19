# BRIEF n03M: Jade Elder (Pandaren)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `staff_point+cast_shoot`; nota: jade glaive polearm held upright, urn and keg on back
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Cortina de contas jade pendurada em toda a aba do chapéu (ícone): anel em planta, único  
  Veredito: manter: idem; chapéu laqueado jade (cor) vale mais que a cortina de contas (fina)
- [S, impacto 2] Chapéu laqueado jade no lugar da palha; lâmina da glaive jade 1,3x  
  Veredito: manter

## Par confundível
| pandas de chapéu (`n03E`, `n03T`, `n03G`, `n03O`, `n03M`, builder) | seis discos laranja | `n03O` sem chapéu (decisão), `n03T` capuz ocre, `n03M` chapéu laqueado jade, `n03G` chapéu jade escuro; `n03E` e builder ficam de palha |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): chapéu cônico laqueado JADE claro (com anel de contas jade sob a aba) + lâmina larga de jade da glaive à frente do chapéu
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): túnica azul-ardósia / peitoral jade pálido / urna e barril castanhos; topo = chapéu jade claro com botão dourado; acento = lâmina jade saturada; preto virou carvão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura a glaive grossa inclinada à frente (cabo passa para trás); mão esquerda pende; tronco reto (caster)
- Locomoção visível (pernas, rodas, asas): pernas curtas à vista sob a túnica, sandálias carvão
