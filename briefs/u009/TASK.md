# TASK u009

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u009.py`, a sheet atual (`artifacts/model-sheets/hand/u009/sheet.png` do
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
| 1 | manto roxo-ameixa, chifres creme 1,5x, cajado inclinado com cristal grosso, fogo da mão livre erguido, ombreiras na coluna; off disc 0,12; cast_shoot e staff_point PASS; 1248 tris | PASS (falhou só R7 leve: ombreiras quase retas; obs.: chifres leem como ponta única de perfil) |
| 2 | p3: ombreiras em cunha de 6 lados (caem do pescoço até a ponta, debrum dourado, recorte por baixo), chifres abertos para fora e para a frente e mais grossos (os dois aparecem de perfil na câmera de partida; altura igual), braços finos (0,22 -> 0,18/0,13 no cotovelo) com manga em sino e punho lilás, mão de osso em luva + polegar, casaco aberto na frente (fenda escura com debrum lilás) e duas pregas atrás na barra macia, costelas/esterno/dentes/olhos/fivela/cinto/cajado em cunhas (sem caixas); caixa 3,26 x 1,60 (igual); off disc 0,12; cast_shoot 0,59 PASS (igual; move 0,65 igual), staff_point 0,75 PASS (igual; move 0,80 igual); gap 0,006/0,018 (antes 0,017/0,006; limite 0,08); 1300 tris; mesh_lint 0/0/0 | autoavaliação: R1-R8 PASS; R7 agora com margem (1a); os dois chifres leem em 2a/2d |
