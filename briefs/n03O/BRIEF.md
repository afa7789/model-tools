# BRIEF n03O: Drunken Brewmaster (Pandaren)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop+slice_horizontal`; nota: green jerrycan in one hand with hose to a back keg (no mug)
- Papel: **brute** -> colunas idle/walk de data/unit_anim.tsv = `idle_brute` / `walk_brute`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Tirar o chapéu: cabeça de panda descoberta, branca com manchas pretas (ícone), que é o ponto mais claro visto de cima  
  Veredito: manter (depende de decisão): isolado (VQA): marrom de chapéu, do tamanho do Footman. todos os pandas de chapéu de palha são o mesmo disco laranja visto de cima; cabeça branca e preta é o maior ganho da raça
- [S, impacto 3] Barril das costas 1,4x com aros claros e mangueira grossa até o galão verde 1,3x na mão  
  Veredito: manter

## Par confundível
| pandas de chapéu (`n03E`, `n03T`, `n03G`, `n03O`, `n03M`, builder) | seis discos laranja | `n03O` sem chapéu (decisão), `n03T` capuz ocre, `n03M` chapéu laqueado jade, `n03G` chapéu jade escuro; `n03E` e builder ficam de palha |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): barril grande nas costas (1,4x, aros claros, tampa âmbar acesa que passa da altura do ombro) ligado por mangueira grossa ao galão verde (1,3x) que o punho direito traz à frente do corpo. DECISÃO DO USUÁRIO (vale sobre a linha "tirar o chapéu" acima e sobre o "sem chapéu" do par): o chapéu FICA; ele é creme claro com faixa âmbar larga, diferente da palha ocre lisa de `n03E`/builder.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pelo ferrugem (primário), barril e barriletes de madeira clara (secundário), galão verde-esmeralda (terciário); topo claro = chapéu creme e aros do barril; acento saturado no alto = âmbar (faixa e ponta do chapéu, tampa do barril); mangueira e cinto em carvão.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): brute: ombros largos, punhos escuros pendendo à frente dos joelhos; o punho direito segura o galão à frente e perto do centro; tronco inclinado 16 graus pelo clipe.
- Locomoção visível (pernas, rodas, asas): pernas curtas e grossas de panda, pés escuros.
