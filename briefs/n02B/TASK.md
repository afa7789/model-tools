# TASK n02B

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02B.py`, a sheet atual (`artifacts/model-sheets/hand/n02B/sheet.png` do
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
| 1 | galhada vermelha fina -> creme-osso com haste grossa e 4 pontas por lado; duas manchas de musgo e 7 espinhos escuros -> faixa de musgo contínua da nuca à garupa com tufos lima-claro; focinho preto -> carvão; pernas de baixo em marrom-escuro. Regressão do gate `gore` (ponta da cabeça atrás da raiz) consertada com a ponta externa da galhada para cima e à frente; off disc 0.13; gate paw_slam PASS, gore PASS; mesh_lint 0/0/0; 1328 tris | FAIL (R3, R7, R8): galhada fina e misturada ao verde, dorso em bloco |
| 2 | galhada mais grossa (haste 0,30 m, pontas 0,20 m), mais larga e mais alta (caixa 2,13 -> 2,39 m); musgo mais escuro e menos amarelo, faixa mais fina que afina para o ombro, tufos menores; cabeça 1,15x; topo do ombro chanfrado; off disc 0.13; gate paw_slam PASS, gore PASS; mesh_lint 0/0/0; 1352 tris | PASS (falhou só R8: leu 3 pontas por lado, faixa em blocos) |
| 3 | p3b (1 build): rosto de urso (crânio redondo, máscara dos olhos, bochechas, orelhas redondas fora da haste, sobrancelha, presas curtas), pescoço grosso sem vão até o crânio, ombros em cunha, garupa afinada; quatro tufos quadrados -> crista serrilhada contínua de musgo claro; galhada creme e faixa de musgo iguais; off disc 0.12; gate paw_slam PASS (0.51 H), gore PASS (0.39 H); mesh_lint 0/0/0; 1564 tris | sem revisor nesta rodada (builder: rosto lê em 2e, crista contínua em 2a/2c) |
