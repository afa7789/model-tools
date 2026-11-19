# BRIEF h03N: Greater Elemental Of Earth (Elemental)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `punch+keyed_overhead`; nota: huge bare rock fists with wrist rings, timber strapped on the back
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Crista de três lajes verticais em leque no topo da cabeça, 1,5x e em pedra clara (ícone)  
  Veredito: mudar: a tora nas costas LÊ bem (barra marrom diagonal): manter a tora e acrescentar a crista; passe 2 queria trocar
- [S, impacto 1] Mesmo ocre do h034 com anéis de pulso em cobre claro  
  Veredito: manter

## Par confundível
| `h034` ~ `h03N` | iguais, só o tamanho difere | `h034` ocre com laje clara; `h03N` mantém a tora e ganha crista |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): crista de três lajes claras (creme) em leque no topo da cabeça, correndo da testa à nuca, com brasa laranja entre elas; segunda marca: tora de madeira castanho-avermelhada em diagonal nas costas
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): arenito ocre (corpo) / ocre claro (ombros) / marrom-terra (punhos e pés); topo = crista creme; acento = brasa laranja entre as lajes da crista, fenda dos olhos e veio do peito; argolas de pulso em cobre claro; tora castanho-avermelhada
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): bruto sem arma: os dois punhos enormes pendem à frente dos joelhos, ombros enormes, tronco inclinado à frente; igual parado e andando
- Locomoção visível (pernas, rodas, asas): duas pernas grossas de pedra
