# TASK n02S

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02S.py`, a sheet atual (`artifacts/model-sheets/hand/n02S/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [x] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [x] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [x] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [x] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [x] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [x] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
| 1 | pose fwd: besta com arco de aço e virote-bomba nas duas mãos (braços por joints), pá deitada nas costas, pelo cinza-creme, lenço verde-água (acréscimo do builder: acento e separação do par), pernas marrom-carvão (sem preto); besta baixa e apontando para o chão; off disc 0,15; gate throw PASS (0,94 H); 892 tris | sem revisor (olho do builder: besta escondida sob a cabeça) |
| 2 | besta nivelada e mais alta, passando do focinho; off disc 0,18; gate throw PASS (0,90 H); 892 tris | FAIL R3, R8 (besta com 1 a 2 px, lê como corpo a corpo) |
| 3 | besta 1,5x mais grossa e mais longa, coronha marrom-carvão, virote-bomba e chama maiores, cabeça recuada (HEAD_Z 0,38), lâmina da pá para trás como contrapeso; off disc 0,16; gate throw PASS (0,97 H); 900 tris | sem revisor (olho do builder: arco claro some no pelo creme) |
| 4 | arco da besta em azul-petróleo; off disc 0,16; gate throw PASS (0,97 H; a mão direita solta a besta e arremessa, a besta fica nivelada na esquerda); 900 tris | PASS 7/8 (R8 parcial: do outro lado a besta fica atrás do corpo) |
| 5 | p3: braço em cunhas com cotovelo marcado e pulso fino (0,17 a 0,12; 0,145 a 0,10), mãos de verdade na besta (mitene fechada na coronha e polegar por cima, as duas), fivela, duas bolsas no cinto e abas curtas de casaco sobre as coxas; off disc 0,16; gate throw PASS 1,03 H; mesh_lint 0/0/0; 984 tris | sem revisor (julgado pelo builder) |
| 6 | p3 r2 (revisor cego: R8,R11): pá mais curta com lâmina escura encostada nas costas abaixo do ombro (era a cunha clara solta); besta com coronha fina, arco largo atravessado à frente e corda, virote-bomba menor e 0,12 mais curta (off disc passava de 0,20); focinho de hiena mais comprido e orelhas maiores; 2 builds; off disc 0,18; gate throw PASS 0,97 H; mesh_lint 0/0/0; 996 tris | aguardando revisor |
| 7 | p3 r3 (R9,R10): braços mais grossos em pelo marrom-acinzentado escuro (destacam do tronco creme e da besta), cotovelos abertos para os dois aparecerem de frente, mitenes e polegares maiores em marrom-carvão na coronha; off disc 0,18; gate throw PASS 0,88 H; mesh_lint 0/0/0; 996 tris | aguardando revisor |

## Leva sequencial (2026-11-20)
1o julgamento em jogo (ficha corrigida: besta de virote-bomba à frente, pá nas costas): 1 PASS e 1 FAIL (M1 M3 M6: besta e virote finos). r1: arco 1,4x, bomba do virote 1,35x. Revisor: PASS (nenhum item falha; pá das costas fina).
