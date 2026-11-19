# TASK builder_corrupted

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/builder_corrupted.py`, a sheet atual (`artifacts/model-sheets/hand/builder_corrupted/sheet.png` do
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
| 1 | manto ardósia-esverdeado (era oliva), capuz topo claro, vazio petróleo, cajado madeira clara 0,15 m (era 0,09), barra em 6 farrapos longos em estrela; off disc 0,02; gate chop PASS; 980 tris | FAIL (R2: lanterna e cajado mudam entre idle e walk; R8: lanterna some do outro lado) |
| 2 | lanterna maior, sem barras, pendurada no centro do peito (osso spine): igual parada e andando, verde dos dois lados; off disc 0,02; gate chop PASS; lint 0/0/0; 956 tris | PASS 8/8 (ressalva: cajado fino em 3c/3e) |
