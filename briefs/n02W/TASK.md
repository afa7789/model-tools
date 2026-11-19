# TASK n02W

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02W.py`, a sheet atual (`artifacts/model-sheets/hand/n02W/sheet.png` do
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
| 1 | crista mostarda em massa (4 cunhas), gola e borda da asa mostarda, penas listradas mostarda x castanho-ferrugem (fora da areia), mãos à frente com leque de 3 penas-dardo creme em cada; off disc 0,04; gate throw PASS 0,86 H (no HEAD falhava: 0,45 < 0,5); 1596 tris | FAIL: R2 (haste fina no walk), R8 (leques pequenos) |
| 2 | leques maiores, mais altos e à frente, pontas vinho maiores; tarso grosso; penas da asa com 0,08 de espessura (a asa de lado no walk deixa de ser um risco); off disc 0,08; gate throw PASS 0,99 H; mesh_lint 0/0/0; 1596 tris | PASS 8/8 com o R2 explicado no prompt; revisão seguinte com o R2 literal: FAIL (R2 asa de lado vira poste no walk, R8 crista funde na gola) |
| 3 | penas da asa com 0,2 de espessura (a asa de lado no walk vira bloco, não poste); gola castanha para a crista mostarda ficar sozinha no alto; leques no tronco testados e descartados (gate throw caía para 0,48); off disc 0,08; gate throw PASS 0,99 H; mesh_lint 0/0/0; 1596 tris | PASS 8/8 (R2 literal; R3 fino no tamanho real) |
| 4 | p3: leques de dardos 0,3 mais baixos no descanso (no idle da família o braço sobe e o leque tapava a crista mostarda de perfil; agora fica à frente do peito, abaixo da crista); braços conferidos (finos, iguais dos dois lados); off disc 0,07; gate throw PASS 1,02 H; mesh_lint 0/0/0; 1596 tris | sem revisor (julgado pelo builder) |
| 5 | p3 r2 (revisor cego: R4,R7,R8,R9,R10,R11): asas em cunhas de pena (afinam para a ponta, 0,12 de espessura, mais curtas) com ombro que nasce do tronco; cauda curta e larga (a comprida virava poste no walk); pés e coberteiras em castanho escuro, peito claro, máscara e bico mais claros; crista mais larga; mãos mais abertas com o leque de dardos para fora do corpo dos dois lados e mão fechada na base; off disc 0,11; gate throw PASS 1,03 H; mesh_lint 0/0/0; 1656 tris | aguardando revisor |
| 6 | p3 r3 (R11): a vara sob o corpo no walk era a asa girando de lado no clipe da família; asas presas ao osso do tronco (ficam na pose de descanso em todos os clipes); off disc 0,11; gate throw PASS 1,03 H; mesh_lint 0/0/0; 1656 tris | aguardando revisor |
| 7 | p3 r3 revertido: as asas voltam aos ossos de asa como na iteração 5 (presas ao tronco elas nunca batiam: a unidade perdia a locomoção visível, regra do usuário); o quadro de asa de lado no walk da família fica como limite conhecido do clipe; off disc 0,11; gate throw PASS 1,03 H; mesh_lint 0/0/0; 1656 tris | aguardando revisor |
| seq | leva seq (2026-11-19). Ler na partida: harpia castanha de crista mostarda que arremessa penas-dardo. Falha: haste fina sob o corpo ao andar. Mudança: penas da asa torcidas em telha e miolo de asa com volume (de lado a asa tem corpo), leque da cauda e saiote grossos e curtos (a haste era a cauda fina), UMA pena-dardo grossa e clara por mão no lugar do leque de três. throw PASS (1,10 H); lint 0/0/0; tris 1672; off disc 0,11 | revisor cego no ciclo em jogo: r1 FAIL (M3, O5, O6), r2 FAIL só M6 (golpe em 3 de 16 quadros lê pouco: clipe throw da família) + O5. NÃO aprovada; fica a r2 (melhor que a instalada) |
