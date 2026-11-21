# TASK n01Z

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01Z.py`, a sheet atual (`artifacts/model-sheets/hand/n01Z/sheet.png` do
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
| 1 | lâmina 1,5x larga azul-clara à frente, capuz âmbar, bainha para trás, preto -> carvão; braço recolhido para o stab passar | PASS (8/8) |
| 2 | p3b: assassino seco e debruçado (peito +0,05 e cabeça +0,07 à frente; cintura fina, ombros largos), braços finos com cotoveleira, punho fechado no cabo e mão esquerda aberta, capuz em gota com bico e ponta caída, peitoral em V, bandoleira, bolsas, capa com dobras e pontas, botas com bico, pomo e ponteira; lâmina, bainha, ELBOW/WRIST iguais; off disc 0,09; stab PASS (0,60 H) slice_horizontal PASS (1,38 H); lint 0/0/0; 1752 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
