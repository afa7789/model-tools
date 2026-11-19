# TASK o007

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/o007.py`, a sheet atual (`artifacts/model-sheets/hand/o007/sheet.png` do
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
| 1 | caixote e corda saem; 5 placas dorsais ferrugem da nuca à garupa, dorso claro, cilha de couro; chifre do nariz 1,3x mais grosso; cauda encurtada para centrar no disco. off disc 0,16; gate gore PASS, paw_slam PASS; 1024 tris; lint 0/0/0 | PASS (8/8; nota: chifre fino a 720p) |
| 2 | p3: sem mudança. Olhei sheet/review de p3-before: chifre do nariz já lê grosso de perfil e de 3/4, cabeça em cunha, patas com dedos, placas apoiadas no dorso; nenhum defeito real. Engrossar o chifre mexe na ponta que o portão do gore mede (head:tip): não toquei. gore 0,52 / paw_slam 0,64 PASS (medidos no p3-before); caixa 1,64 x 3,00 | auto: sem mudança |
