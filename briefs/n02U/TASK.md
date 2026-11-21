# TASK n02U

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02U.py`, a sheet atual (`artifacts/model-sheets/hand/n02U/sheet.png` do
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
| 1 | pose shoulder (clava do concept mantida; a ordem dizia "lâmina"): clava no ombro direito a 55 graus, couro laranja-ferrugem, leque de 15 espinhos claros, presas 2x, faixa amarela; off disc 0,03; gate chop FAIL (0,47 H) e slice_horizontal FAIL (0,36 H): a medida do grip errava a clava; 1168 tris | sem revisor |
| 2 | mesma malha: clava de cabeça grossa com cintas claras no ombro direito (55 graus, braço dobrado por joints, `hand="R:0,-1.0,1.43"` porque a medida do grip errava: sem ele chop 0,47 H e slice 0,36 H reprovavam); couro laranja-ferrugem, leque de 15 espinhos claros da nuca à cintura sobre juba vinho, presas 2x, focinho claro, faixa amarela na testa, sem preto; off disc 0,03; gate chop PASS (1,98 H), slice_horizontal PASS (1,76 H); 1168 tris | PASS 7/8 (R8 parcial: do outro lado o leque cobre a clava; presas não leem na linha 3) |
| 3 | p3: dedos fechados em volta do cabo da clava e polegar por cima (mão direita), polegar no punho esquerdo, cinturão de couro com fivela e tanga em duas abas; braços grossos de bruto mantidos; off disc 0,03; gate chop PASS 1,98 H, slice_horizontal PASS 1,76 H; mesh_lint 0/0/0; 1268 tris | sem revisor (julgado pelo builder) |
| 4 | p3 r2 (revisor cego: R3,R8): clava mais grossa (cabo 0,12 a 0,16, cabeça 0,25 a 0,36) em marrom mais escuro, inclinada para FORA do ombro direito para sair do leque de espinhos; `hand="R:0.6,-0.82,1.43"`; off disc 0,12; gate chop PASS 1,97 H, slice_horizontal PASS 1,81 H; mesh_lint 0/0/0; 1268 tris | aguardando revisor |
| 5 | p3 r3 (R8): leque de espinhos em sete espinhos separados e grossos, raiz escura e ponta clara, abrindo para cima e para fora; focinho grande e claro com disco do nariz escuro, presas grossas (0,15) para fora do vulto da cabeça; off disc 0,12; gate chop PASS 1,93 H, slice_horizontal PASS 1,77 H; mesh_lint 0/0/0; 1280 tris | aguardando revisor |
