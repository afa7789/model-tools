# BRIEF u00D: Lich King (Undead)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `staff_point+cast_shoot`; nota: cane with green canister head in one hand, book in the other (no sword)
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Capacete-cúpula de vidro 1,5x em verde-gelo claro com a caveira creme dentro (ícone): cúpula brilhante é o topo visto de cima  
  Veredito: manter, conferir a cor: isolado (VQA): figura clara, creme com verde, do tamanho do Footman; na multidão não o achei. A cúpula clara e os ombros largos ficam; a troca do casaco para osso/gelo precisa ser conferida no GLB, porque na foto ele já lê claro
- [M, impacto 3] Casaco de marrom para branco-osso/cinza-gelo com ombros quadrados 1,3x; cristais verdes dos pés subidos para os ombros  
  Veredito: manter

## Par confundível
| casacos marrons do Undead (`u005`, `u009`, e invocadas) | blocos marrons; `u00D` isolado já lê claro | uma cor por função, como no passe 2: carvão, roxo, osso/gelo, oleado petróleo, ferrugem, cinza-campanha, cinza-chumbo |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cúpula de vidro verde-gelo 1,5x com a caveira creme (topo), mais cristais verdes nos ombros quadrados
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário branco-osso/cinza-gelo (casaco), secundário cinza-gelo azulado (barra, mangas), terciário dourado/latão; topo = cúpula verde-gelo clara; acento = verde vivo (cristais dos ombros, botijão do cajado, olhos); botas carvão
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado grosso inclinado à frente (botijão verde na ponta alta, passando do corpo); mão esquerda pende com o livro; tronco reto
- Locomoção visível (pernas, rodas, asas): pernas de osso com botas carvão
