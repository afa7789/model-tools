# TASK n03C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03C.py`, a sheet atual (`artifacts/model-sheets/hand/n03C/sheet.png` do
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
| 1 | modelo novo a partir do u001 (wraith): sem chapéu, mortalha creme-osso com capuz, barra em 8 tiras, rosto oco com dois olhos âmbar (cor do ícone), braços estendidos à frente; o idle da família erguia os braços acima da cabeça; off disc 0,12; gate keyed_pulse PASS; 544 tris: sem revisão | - |
| 2 | braços caídos à frente no descanso (idle e walk mais próximos); saia e farrapos em cinza; hand="L:-" (os farrapos mediam como lâmina; o u001 mede mãos vazias); off disc 0,05; gate keyed_pulse PASS (u001 também PASS); mesh_lint 0/0/0; 544 tris | FAIL (R4: bege uniforme na linha 3; R8: capuz, tiras e mangas não se leem) |
| 3 | degraus de valor: capuz e peito creme, saia cinza-pedra, 6 tiras mais longas e largas em cinza-pedra e cinza-ferro; borda escura do capuz em volta do rosto, olhos maiores; mangas mais grossas com punho e farrapos escuros; off disc 0,04; gate keyed_pulse PASS; mesh_lint 0/0/0; 580 tris | PASS (falha só R8: tiras e mangas não se distinguem no perfil a 22 px) |
