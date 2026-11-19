# TASK n01E

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01E.py`, a sheet atual (`artifacts/model-sheets/hand/n01E/sheet.png` do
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
| 1 | Paleta sem preto chapado (casco e chapa carvão-vinho, canos e cintas ferro cinza-vinho, ouro só nas rodas); caveira de demônio com chifres em laranja-brasa na boca do canhão (osso `head`, recua no tiro); segundo cano curto ao lado (x+, um pouco acima); chapa traseira escura de borda vermelha fina; presas de osso 1,3x. off disc 0,23 OVER; tris 1460 | sem revisor (ajuste antes) |
| 2 | Presas recolhidas (abrem para fora e para baixo em vez de avançar) e chifres da caveira mais baixos e abertos. off disc 0,19; attack_gate keyed_fire PASS (já passava no HEAD); mesh_lint degenerate/flipped/boundary = 0; tris 1460 | PASS 8/8 (ressalva: segundo cano pouco distinto a 720p) |
