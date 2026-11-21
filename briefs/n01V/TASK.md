# TASK n01V

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01V.py`, a sheet atual (`artifacts/model-sheets/hand/n01V/sheet.png` do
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
| 1 | tampa do barril em creme com X vermelho; barril 0,12 m mais à frente e aba do chapéu menor para a tampa ficar à vista de cima; pavio e faísca 2x na frente da tampa; chapéu de azul-cinza para palha clara; capa de quase preto para vinho escuro; braços alongados para continuar abraçando o barril (joints iguais); off disc 0,07; attack_gate keyed_ram PASS; mesh_lint 0/0/0; 1156 tris | PASS (R7 FAIL: de lado tronco e barril formam bloco; R1-R6, R8 PASS) |
| 2 | p3c perna 2 (polimento): braços finos em cunha, mãos abertas com polegar no barril. keyed_ram PASS; off disc 0,07; tris 1300 | 9/10 na folha, FAIL R10: a foto de jogo saiu vazia (a unidade explode no alvo antes da foto). NÃO aprovada |
