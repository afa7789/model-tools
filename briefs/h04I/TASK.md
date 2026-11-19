# TASK h04I

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h04I.py`, a sheet atual (`artifacts/model-sheets/hand/h04I/sheet.png` do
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
| 1 | Chifres em lira mais abertos e grossos, carvão-vinho com pontas creme; aro verde deitado no topo dos chifres; orelhas pontudas longas; crescentes das mãos 1,5x, mais grossos, em creme; olhos da máscara cortados; pele violeta (fora do azul de time), máscara latão mais clara, sem preto chapado. off disc 0,10; tris 1124 | sem revisor (o aro cobria os chifres) |
| 2 | Aro menor e mais fino entre os chifres; chifres 1,4x mais abertos com pontas creme para fora do aro. off disc 0,10; attack_gate dual_slice PASS, dual_chop PASS (já passavam no HEAD); mesh_lint degenerate/flipped/boundary = 0; tris 1124 | PASS 8/8 (obs.: violeta baixo em valor sobre o disco azul) |
| 3 | p3c: braços finos caídos com cotovelo dobrado (eram abertos em A, grossos), punho fechado com polegar no cabo, lâminas à frente dos quadris; pernas afinadas com joelho, panturrilha e casco em cunha. off disc 0,14; dual_slice+dual_chop PASS; tris 1204 | revisor cego p3: PASS 10/10 |
