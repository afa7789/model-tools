# TASK h06U

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h06U.py`, a sheet atual (`artifacts/model-sheets/hand/h06U/sheet.png` do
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
| 1 | mina 1,5x em aço claro com espinhos vermelhos grossos, à frente do corpo na mão esquerda; um único braço-garra dourado grosso no eixo, por cima da cabeça; mochila em cunha; chave inglesa mais grossa e clara; botas escuras, preto para carvão; off disc 0,13; attack_gate chop PASS; mesh_lint 0/0/0; 1460 tris | FAIL (R3, R8: garra e chave fundem-se à mochila; a mina some do outro lado sobre o disco vermelho; R1, R2, R4-R7 PASS) |
| 2 | a mina passa para a pinça do braço-garra: à frente e acima da cabeça, no eixo (lê dos dois lados e fora do disco); bola quase branca, espinhos laranja-vermelhos; pinça em V; cabeça da chave inglesa maior; mão esquerda livre; off disc 0,16; attack_gate chop PASS; mesh_lint 0/0/0; 1444 tris | PASS (R8 FAIL parcial: braço-garra funde-se à mochila e a chave inglesa não lê na linha 3; R1-R7 PASS) |
