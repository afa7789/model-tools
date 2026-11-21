# TASK n02K

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n02K.py`, a sheet atual (`artifacts/model-sheets/hand/n02K/sheet.png` do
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
| 1 | preto -> vinho-castanho com remendos chapados; manto curto do capuz em sino (ombro caído); máscara mais saliente; volante 1,5x em latão, do lado do corpo para a frente do peito, nas duas mãos, inclinado 45 graus; braços na pose do papel. Sheet de concept: `SHEET_ID=e00E-b` (não há refs/n02K). off disc 0,15; `chop` PASS (1,56 H), `slice_horizontal` PASS (1,37 H) (no HEAD: 0,81 e 0,76, PASS); 1184 tris; lint 0/0/0 | PASS 8/8 (ressalvas: de perfil o volante lê disco dourado, os raios só de frente; vinho sobre o disco vermelho é o par mais fraco) |

Nota: depois da revisão a ponta do capuz foi endireitada (o tampo inclinado passava 0,05 m da altura do HEAD); altura medida (mesh_lint pivot.height) 2,819 m contra 2,831 m do HEAD; gates refeitos: `chop` PASS (1,59 H), `slice_horizontal` PASS (1,39 H). `clips.png` conferido: o volante sobe e desce à frente, sem atravessar a cabeça. A caixa de descanso ficou mais funda (volante à frente): conferir a pegada de colisão na instalação.
| 2 | p3c perna 2: papel fwd, braços de criança mais finos, capuz/ombros um tom acima (3E373C), máscara mais larga. gates PASS; off disc 0,15; tris 1184 | 2a FAIL 8/10 (R4, R6); 3a PASS 9/10 (R6 acento do alto fraco) |
