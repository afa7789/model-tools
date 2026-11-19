# TASK o001

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o001.py`, a sheet atual (`artifacts/model-sheets/hand/o001/sheet.png` do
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
| 1 | Telhado de couro cru claro com beiral um tom abaixo e cumeeira laranja; caixa de madeira escura alargando para cima; cesto 1,3x; saem as quatro tochas dos cantos; aríete em cunha com duas presas creme na proa; rodas 0,34. off disc 0,05; keyed_recoil PASS; 960 tris; lint 0/0/0 | PASS (8/8) |
| 2 | p3: sem mudança. Olhei sheet/review de p3-before: telhado em águas, rodas raiadas, presas e braço da catapulta sem bloco solto nem base em pedestal; nenhum defeito real. keyed_recoil 0,41 PASS (medido no p3-before); caixa 2,10 x 3,14 | auto: sem mudança |
