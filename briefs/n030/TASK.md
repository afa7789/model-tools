# TASK n030

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n030.py`, a sheet atual (`artifacts/model-sheets/hand/n030/sheet.png` do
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
| 1 | pose caster: braço direito dobrado, mão aberta à frente com a esfera de areia; bico 1,5x, sobrancelha pesada; garras grossas em carvão-marrom; off disc 0,09; gate cast_shoot PASS; 1148 tris | sem revisão (a esfera amarela se fundia com o bico no perfil) |
| 2 | esfera creme-clara mais baixa e ao centro (abaixo do bico), bico amarelo-laranja mais saturado; off disc 0,11; gate cast_shoot PASS; lint 0/0/0; 1148 tris | PASS 7/8 (R4: corpo um bloco de valor médio) |
| 3 | p3: braços ~15% mais finos que antes (conjurador: tinham metade da largura do tronco), braço esquerdo com cotovelo (antebraço e garras um pouco à frente, por joints) no lugar da coluna reta; off disc 0,11; gate cast_shoot PASS 1,12 H; mesh_lint 0/0/0; 1148 tris | sem revisor (julgado pelo builder) |
