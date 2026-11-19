# TASK n01S

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01S.py`, a sheet atual (`artifacts/model-sheets/hand/n01S/sheet.png` do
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
| 1 | pose brute (ombro, cotovelo, pulso e punho à frente dos joelhos, joints junto); corpo piche-avermelhado; costelas de ferro creme-aço largas no peito sobre brasa vermelha; espinha com vértebras e 3 pares de costelas por cima da corcunda e dos ombros; fenda vermelha grossa na cabeça; pingos grossos; hand="L:-;R:-". off disc 0.08; gate punch PASS, fist_slam PASS; tris 1388 | sem revisão |
| 2 | cabeça e punhos mais à frente (orientação no perfil); riscos vermelhos dos braços menores. off disc 0.10; gate punch PASS, fist_slam PASS; mesh_lint 0/0/0; tris 1388 | PASS (R1 a R8) |
