# BRIEF n00E: Flesh Golem (Undead)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+cast_shoot`; nota: huge blocky metal gauntlet fist on one arm, big hook hand on the other, horned helm
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Chifres do elmo 1,3x e mandíbula de presas creme (ícone); tirar as faixas azuis das canelas  
  Veredito: manter: escuro com dourado lê; chifres ok

## Par confundível
| `u007` ~ `n00E` | rosa enorme x escuro com dourado: **já separam em cor**; `u007` lê como "carne" | `u007` verde-doente para bater com as skills |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): elmo carvão com dois chifres claros 1,3x e mandíbula de presas creme; ombreiras escuras de borda dourada
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): carne rosada (primário) / carvão-vinho de elmo, ombreiras e grevas / cinza das manoplas; chifres claros no topo; dourado nas bordas, olho vermelho; faixas azuis das canelas removidas
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): brute: cotovelos à frente, punho de manopla (direita) e gancho (esquerda) pendendo à frente dos joelhos; ombreiras na coluna; o clipe inclina o tronco 16 graus
- Locomoção visível (pernas, rodas, asas): pernas grossas à vista
