# BRIEF n026: Furbolg Shaman (Nature)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: totem staff jab; heal
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 2] Manter o chapéu cônico de palha; cajado-totem inclinado à frente com folhas douradas na ponta (ícone de Rejuvenation)  
  Veredito: manter: par idêntico confirmado: laranja com chapéu verde nos dois

## Par confundível
| `n026` ~ `n028` | idênticos | `n028` sem chapéu, cabeça listrada |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): chapéu cônico de palha clara, largo, cobrindo cabeça e ombros (a maior superfície vista de cima).
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário palha clara (chapéu, com aba e faixa mais escuras), secundário roxo (pelo), terciário ocre (braçais, pés) e faixas creme nas canelas; acento = folhas douradas vivas na ponta do cajado-totem, à frente da aba; manto de folha verde nas costas; garras em ameixa escura.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado-totem inclinado à frente (bloco de totem com rosto claro e folhas douradas na ponta, passando à frente do chapéu); braço esquerdo pendurado com garras (balança no walk); urso curvado, focinho à frente sob a aba.
- Locomoção visível (pernas, rodas, asas): duas pernas curtas de urso com faixas creme e pés ocre.
