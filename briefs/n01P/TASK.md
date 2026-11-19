# TASK n01P

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01P.py`, a sheet atual (`artifacts/model-sheets/hand/n01P/sheet.png` do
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
| 1 | corpo azul-esverdeado escuro, pescoços 1,4x em leque com placas creme, crista dorsal laranja 1,5x até a cauda, crista na nuca e coroa laranja nas cabeças (a do centro maior), cauda encurtada (off disc 0.32 OVER -> 0.17); gate keyed_spit_volley PASS; 1836 tris | FAIL (R1, R3, R8: pescoços empilhados no perfil) |
| 2 | pescoços dos lados para a frente, o do centro recuado e mais alto; off disc 0.05; gate PASS; 1836 tris | FAIL (R5: vulto maior que o disco) |
| 3 | conjunto compacto: pescoços dos lados mais para cima, cauda mais curta (z -2,3); off disc 0.08; gate PASS; 1812 tris | FAIL (R3, R8: pescoços fundidos num bloco creme) |
| 4 | cabeças em degraus (frente-baixa, meio, centro alto e recuado), placa creme mais estreita e marrom mais escuro para separar os pescoços; off disc 0.03; gate keyed_spit_volley PASS; mesh_lint 0/0/0; 1812 tris | PASS (R1 a R8; ressalva: de perfil o terceiro pescoço se sobrepõe) |
