# TASK hfoo

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/hfoo.py`, a sheet atual (`artifacts/model-sheets/hand/hfoo/sheet.png` do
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
| 1 | modelo do coordenador como estava (fuzil 2,87 m, baioneta em guarda baixa); BRIEF preenchido | FAIL: R3 (lâmina ~2 px, cano escuro some na pedra), R6 (sem acento no alto), R7 (ombro em 90 graus, tronco reto) |
| 2 | fuzil encurtado para 2,3 m e engrossado ~1,5x (coronha larga, cano em aço médio, baioneta creme larga); faixa dourada no capacete; ombros em cunha, cintura mais estreita; gola azul -> cáqui. attack_gate: `attack` (stab) thrust 0,47 < 0,5 depois de encurtar (2 tentativas de pose, não resolveu); `attack2` passa | PASS 8/8 (R3, R6, R7 no limite; ressalva: a arma lê lança curta/adaga mais que fuzil) |
