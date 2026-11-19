# TASK n015

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n015.py`, a sheet atual (`artifacts/model-sheets/hand/n015/sheet.png` do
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
| 1 | manto de marrom para índigo-sombra com capuz pontudo um tom acima; orelhas turquesa-claras mais grossas saindo do capuz; cajado grosso inclinado à frente na mão direita (papel caster) com o cristal de gelo ciano no topo; saem martelo, lanterna da mão esquerda e tubos de osso finos; bolsas e pernas sem preto; off disc 0,14; tris 740 | sem revisor (índigo azulado demais para o disco azul; altura acima da de antes) |
| 2 | índigo puxado para o violeta, ponta do capuz e cristal baixados (altura do modelo igual à de antes); off disc 0,14; gate cast_shoot PASS; mesh_lint 0/0/0; tris 740 | PASS (R1 a R8) |
| 3 | p3b: postura mais ereta (pelve e cabeça recuadas: metade da curvatura), braços finos com manga que abre no punho, mão direita fechada na haste e esquerda aberta com polegar, ombros sem vão; capuz em gota com ponta clara, rosto de queixo estreito; bolsas em cunha com aba, cinto, dobras na barra; pernas em cunha, joelheira, botas com biqueira e cano; off disc 0,14; gate cast_shoot PASS; mesh_lint 0/0/0; tris 1536 | autoavaliação estrita: ok |
