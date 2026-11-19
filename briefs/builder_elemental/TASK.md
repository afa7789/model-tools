# TASK builder_elemental

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_elemental.py`, a sheet atual (`artifacts/model-sheets/hand/builder_elemental/sheet.png` do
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
| 1 | fenda de brasa engrossada (0,16 m) e estendida por cima da cabeça e dos dois ombros; laje deitada no ombro esquerdo sobrando para trás, segura por baixo pelo braço esquerdo (laje e braço na coluna: não balançam); picareta 1,5x à frente na mão direita, cabo 0,16 m e cabeça de aço claro em arco deitado (`hand="R:-0.26,0.74,0.7"`: a medida pegava a cabeça de lado); saem as faíscas finas; off disc 0,07; gate tool_pickaxe PASS (1,68 H); lint 0/0/0; 888 tris | FAIL (R4: pés pouco escuros, laje é o maior bloco claro; R7: laje em caixa) |
| 2 | laje menor, de pontas chanfradas, em bege (um tom abaixo da cabeça); pernas e pés castanho-escuros e pés mais largos; cabeça de pedra mais clara e de topo mais estreito; barriga mais estreita na cintura; cabeça da picareta mais grossa; off disc 0,07; gate tool_pickaxe PASS (1,79 H, linha 0,81; depois da revisão o sinal lateral do `hand=` foi corrigido para `R:-0.26`, review.png idêntico); lint 0/0/0; 924 tris; altura 2,20 m (HEAD 2,18) | PASS 7/8 (R7: ombros e tronco blocados de frente) |
| 3 | fase 3 (anti-caixa de frente): tronco com cintura mais fina que o peito e peito que fecha em cunha para o pescoço; pedregulhos dos ombros inclinados (abrem para fora embaixo, fecham para o pescoço em cima, brasa no topo) no lugar dos pinos retos; braço direito afina até um cotovelo de pedra marcado e o antebraço abre para o punho, polegar no punho da picareta. Picareta e laje iguais. off disc 0,07; gate tool_pickaxe PASS (1,79 H); lint 0/0/0; 956 tris, 47 peças | sem revisor (julgado pelo builder) |
