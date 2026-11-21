# TASK n02M

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02M.py`, a sheet atual (`artifacts/model-sheets/hand/n02M/sheet.png` do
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
| 1 | pose do papel fwd: tubo de foguete 1,5x no ombro direito, nivelado à frente (no bone spine), ogiva laranja-vermelha saindo da boca, funil dourado do escape atrás, mão direita no punho e esquerda apoiando a frente; tubo em verde-azinhavre claro (matiz próprio visto de cima); elmo-domo de aba larga 1,2x em aço claro; jaqueta e ombreiras de vermelho para petróleo-verde; off disc 0,09; attack_gate keyed_back_tube_fire PASS (mas o clipe curva o tronco 84 graus e o tubo do ombro aponta para o chão: ver pendência); mesh_lint 0/0/0; 1300 tris | PASS (R7 FAIL: de frente a cabeça com aba larga e o ombro do tubo leem como bloco; R1-R6, R8 PASS) |
| 2 | p3c perna 2: sem mudança de malha | R10 no ciclo de ataque: PASS |
