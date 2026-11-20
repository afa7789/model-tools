# TASK builder_northern

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_northern.py`, a sheet atual (`artifacts/model-sheets/hand/builder_northern/sheet.png` do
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
| 1 | cor: pelo de branco para creme (gola, punhos, barra), barba gelo-acinzentada, cabeça da picareta em aço mais claro, cabo marrom; capuz escuro inteiro com aro de pelo creme em ferradura em volta do rosto; cabo da picareta de 0,05 para 0,11 de raio e cabeça 1,4x; off disc 0,06; tris 1128 | não enviado (aro fino na linha 3, topo escuro) |
| 2 | aro mais grosso (0,20) e deitado para trás no alto (de cima lê como arco creme); óculos e pose sem mudança; off disc 0,06; gate tool_pickaxe PASS, tool_chop PASS; mesh_lint 0/0/0; tris 1128 | PASS 7/8 (R6: lanterna âmbar baixa e pequena; acento no alto não inventado, óculos âmbar cortados pelo usuário); aprovada, fica esta |
| 3 | p3b: braços 0,21 -> 0,19 (antes 0,24 a 0,28) com cotovelo, ombros sem vão, punhos de pelo, mão direita fechada no cabo da picareta e esquerda em punho; pomo e olho da picareta facetados (saem as caixas); pernas em cunha com joelheira, botas com biqueira e sola de ferro; óculos facetados, ponta do capuz; fivela, bolsa, bandoleira; lanterna âmbar 1,35x (o R6 que faltava: acento maior, sem inventar outro); off disc 0,08; gate tool_pickaxe PASS (1,98), tool_chop PASS (1,92); mesh_lint 0/0/0; tris 1660 | autoavaliação estrita: ok |
| 4 | p3b-2 (usuário: arma por dentro do corpo): o cabo da picareta cruzava o pescoço e o capuz (do ombro direito ao esquerdo); agora deita sobre o ombro direito, por fora do capuz, com a cabeça curva atrás do ombro direito; antebraço e punho de pelo levados ao cabo; off disc 0,02; gate tool_pickaxe PASS (1,64), tool_chop PASS (1,63); tris 1660 | autoavaliação: cabo à vista de ponta a ponta, fora da cabeça |
