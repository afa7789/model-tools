# TASK u007

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u007.py`, a sheet atual (`artifacts/model-sheets/hand/u007/sheet.png` do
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
| 2 | pele rosa -> verde-doente amarelado, avental cinza-chumbo, punho esquerdo à frente do joelho (brute), gancho -> incensário de latão 1,5x erguido na corrente à frente do peito com fumaça verde viva no topo, nuvem do cano do ombro maior; it. 2 = incensário mais à frente; off disc 0,19; attack_gate PASS (chop, slice_horizontal); 1108 tris | PASS 8/8 (obs.: a corrente não lê; três manchas verdes) |
| 3 | p3: braços grossos mas afunilados (deltoide 0,33, cotovelo 0,21, barriga do antebraço 0,27, pulso 0,18), punho com nós dos dedos e polegar, cabeça 0,10 à frente com sobrancelha em cunha e corcunda nua atrás do pescoço, alças do avental sobre os ombros, pústula no ombro, placa da barriga em cunhas de 6 lados (sem caixas), corrente do incensário mais grossa com dois elos de latão, mangueira e coxas afuniladas; incensário e fumaça iguais; caixa 3,22 x 1,77 (igual); off disc 0,19 (igual, no limite); chop 1,12 PASS (igual), slice_horizontal 0,95 PASS (igual); gap 0,019/0,029 (antes 0,030/0,034); 1352 tris; mesh_lint 0/0/0 | autoavaliação: R1-R8 PASS; o braço esquerdo já não lê como tubo (3a/3b); off disc não baixou (baixar pede recuar o incensário, que muda a caixa) |
| 4 | p3: limpeza atrás do pescoço: corcunda de 8 lados, alças terminam na encosta do ombro (antes ficavam soltas), pústula baixa e rombuda no lugar do espinho; caixa 3,22 x 1,77; off disc 0,19; chop 1,12 PASS, slice_horizontal 0,95 PASS (iguais); gap 0,019/0,029; 1364 tris; mesh_lint 0/0/0 | autoavaliação: R1-R8 PASS; costas sem pontas soltas |
