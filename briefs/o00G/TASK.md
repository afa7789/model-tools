# TASK o00G

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o00G.py`, a sheet atual (`artifacts/model-sheets/hand/o00G/sheet.png` do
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
| 1 | Pose caster: cajado grosso inclinado à frente na mão direita; estandarte vermelho em forquilha dourada (caixa); faixa diagonal larga; carvão-vinho no lugar do preto. off disc 0,02; cast_shoot PASS; 820 tris | FAIL (R4 pouco valor; R7 estandarte retângulo e ombro em bloco) |
| 2 | Calota creme no topo da cabeça, ombros um tom acima em cunha, barriga afinando, calça e botas mais escuras, estandarte em cunha pendendo de travessa dourada fina com ponteira, cajado 0,15. off disc 0,02; cast_shoot PASS (0,70 H); 844 tris; lint 0/0/0 | PASS (R8 falhou: estandarte pequeno no lado do time vermelho) |
