# TASK h016

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h016.py`, a sheet atual (`artifacts/model-sheets/hand/h016/sheet.png` do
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
| 1 | cabeça e pescoço do grifo de lilás para branco-dourado; pontas do garfo 1,5x, gordas, em ciano vivo + centelha ciano entre elas (topo do garfo na mesma altura); bota em carvão. Asas intocadas. attack_gate: thrust 0,19 < 0,5, igual ao modelo anterior (não vem desta mudança) | PASS (só R8 falha: piloto e garfo têm 1-2 px; a unidade lê 'bicho alado', as asas carregam a identidade) |
| 2 | só reconstruído com o papel `rider`: o garfo fica erguido acima do piloto no idle e no walk (agora na vertical do descanso; o ciano aparece também no perfil pairando). attack_gate mount_cast: FAIL thrust 0,19 < 0,5 (como antes) | não reenviado (visual equivalente ao aprovado) |
