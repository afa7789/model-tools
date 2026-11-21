# TASK n002

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n002.py`, a sheet atual (`artifacts/model-sheets/hand/n002/sheet.png` do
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
| 1 | armadura de oliva para verde-mar, corpo petróleo; crista laranja em 6 cunhas grossas da cabeça ao meio das costas; elmo de trincheira de aço claro (aba larga), escudo de aço com cruz creme; tridente nivelado à frente com garfo deitado de aço claro e haste de latão 0,2 m (era 0,11), na direção medida que menos varre entre idle e walk (o braço pende como o da família); cauda mais longa enrolada para o lado; sai o preto; off disc 0,07; gate stab PASS (0,56 H), chop PASS (1,69 H); mesh_lint 0/0/0; 1136 tris | FAIL (R5, R8; R1 R2 R3 R4 R6 R7 PASS): corpo escuro some no disco vermelho, tridente baixo do outro lado |
| 2 | corpo e armadura clareados (petróleo-escuro -> verde-mar médio, ombreiras verde-mar claro); as duas cunhas da cabeça mais altas, grossas e em pé; haste 0,24 m e dentes 0,22 m; tentativa de braço mais curto (tridente mais alto) descartada antes da revisão: o stab caía para 0,40 H; off disc 0,06; gate stab PASS (1,02 H), chop PASS (0,98 H); mesh_lint 0/0/0; 1136 tris | PASS 7/8 (R8 FAIL: tridente pequeno do lado oposto em 3c, cauda lê pouco) |
| 3 | p3b (acabamento): a medida do grip lia o contrapeso como ponta (os ataques saíam com o cabo à frente): `hand="R:-0.18,1.10,-0.56"` fixa o garfo; tridente na mesma direção e comprimento com a haste PELO punho, punho fechado nela (P.fist); braços em cunhas (0,18 -> 0,145 -> 0,14) com cotoveleira, braço direito 11% mais longo (punho na altura do esquerdo); punho esquerdo fechado na alça; escudo abaulado com aro e umbo (era cilindro chato). off disc 0,05; gate stab PASS (0,54 H, garfo à frente; era 1,02 com o cabo), chop PASS (1,68 H; era 0,98); mesh_lint 0/0/0; 1452 tris | sem revisor nesta rodada (coordenador) |
