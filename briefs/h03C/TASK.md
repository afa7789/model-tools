# TASK h03C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h03C.py`, a sheet atual (`artifacts/model-sheets/hand/h03C/sheet.png` do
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
| 1 | barda dourada (garupeira ouro claro, flancos, peitoral, crinete, testeira); casaco carmim -> oliva; estandarte 1,3x (topo 3,26 m) com o pano virado para o perfil; facão 1,2 m erguido à frente na pose do idle (mesmo método de h03B) | não enviado: pano ouro claro sumia contra a barda |
| 2 | pano do estandarte violeta com faixa ouro claro. attack_gate: FAIL root 0,18 e 0,23 > 0,15 (antes 0,21 e 0,27, e `attack` media a cabeça do cavalo; agora mede o facão) | PASS 8/8 (obs.: estandarte de quina na vista frontal) |
| 3 | papel `rider`: saiu o contorno IDLE_FOREARM_R; braço direito, luva e facão modelados na pose no descanso, com joints. attack_gate slice+chop: strike 1,06 / 1,21 H, FAIL root 0,18 / 0,23 > 0,15 (como antes) | PASS 8/8 (ressalvas: pano do estandarte na altura do capacete no perfil; lâmina com pouco contraste na pedra) |
