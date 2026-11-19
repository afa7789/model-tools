# TASK e005

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e005.py`, a sheet atual (`artifacts/model-sheets/hand/e005/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [ ] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [ ] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [ ] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [ ] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [ ] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [ ] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
| 1 | mudança mínima (brief: sem mudança, lê muito bem): só o escape passa de preto chapado (0x1E1C1C) para carvão (0x3B3A3D); `off disc` 0,06; `attack_gate` keyed_recoil PASS; 1512 tris; mesh_lint degenerate/flipped/boundary 0 | PASS (R4 falha: rodas douradas claras, base não escura; não corrigido: as rodas douradas são a locomoção legível e o brief corta mudanças) |
| 2 | p3: sem mudança (olhadas sheet.png, review.png e clips do estado inicial: sem bloco estranho, peça flutuando ou afundada, nem base em pedestal; rodas fora do casco, besta e virote lêem dos dois lados); script e model.glb intactos (idênticos ao p3-before); off disc 0,06; keyed_recoil strike 0,45 PASS (head, line 0,99); 1512 tris | sem defeito real; as rodas douradas claras ficam (locomoção legível) |
