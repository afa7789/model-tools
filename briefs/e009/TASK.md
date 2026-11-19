# TASK e009

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e009.py`, a sheet atual (`artifacts/model-sheets/hand/e009/sheet.png` do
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
| 1 | pose caster (cajado de cogumelo inclinado à frente, raio 0,10, cabeça verde 0,3 acima do ombro), galhada osso-creme grossa com 5 pontas por lado, poncho castanho com barra em farrapos, crânio creme; off disc 0,10; tris 956 | sem revisão (galhada de perfil lia como espeto) |
| 2 | esgalhos da galhada abertos para a frente e para trás; off disc 0,07; attack_gate cast_shoot PASS; mesh_lint 0/0/0; tris 956 | PASS (R1 a R8) |
| 3 | p3b (1 build): braços finos de conjurador (0,20 -> 0,16 afinando a 0,10) em P.limb com cotovelo atrás, punho fechado no cajado (P.fist), mão grande aberta com pulseira de corda (P.mitten); órbitas em cunha com arco (saíram as caixas), tira a tiracolo e bolsa, pernas em cunha com jarrete, tufo e casco fendido; galhada, poncho, cogumelo e paleta iguais; off disc 0.07; gate cast_shoot PASS (0.49 H); mesh_lint 0/0/0; 1484 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
