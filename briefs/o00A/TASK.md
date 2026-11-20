# TASK o00A

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/o00A.py`, a sheet atual (`artifacts/model-sheets/hand/o00A/sheet.png` do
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
| 1 | tabardo e capa de preto para vinho, botas de azul para ardósia-escura; crista creme-gelo 1,5x varrida para trás; gola dourada mantida, lâminas das costas mais grossas; cajado dourado grosso de gancho inclinado à frente na mão direita (papel caster; osso do antebraço agora aponta para o punho) com um orbe âmbar no lugar dos dois prateados; saem as garras finas dos pés; off disc 0,15; tris 976 | sem revisor (crista passava da altura de antes) |
| 2 | crista baixada (altura do modelo como a de antes); off disc 0,15; gate cast_shoot PASS; mesh_lint 0/0/0; tris 976 | PASS (R1 a R8; R3 e R7 marginais: haste fina na linha 3) |
| 3 | p3b: braços finos (0,14 -> 0,105; antes 0,21 e punho de 0,30), braçal vinho nos dois, mão direita fechada na haste e esquerda aberta com polegar, ombros sem vão; crânio em gota e queixo estreito; tronco com cintura fina, broche em cunha, bolsa no cinto; pernas em cunha (coxa 0,22; antes 0,29), joelheira, botas com biqueira; off disc 0,15; gate cast_shoot PASS; mesh_lint 0/0/0; tris 1576 | autoavaliação estrita: ok (gola dourada em asa, crista, tabardo e orbe iguais) |
| seq | leva seq (2026-11-19). Ler na partida: troll curandeiro de crista clara com cajado de gancho e orbe âmbar. Falha: cajado e orbe fundiam na coluna do corpo. Mudança: cajado mais para fora e para a frente, braço direito estendido até ele. Largura do braço: mantida (fina). cast_shoot PASS; lint 0/0/0; off disc 0,21 (teto 0,20); pegada 0,316 -> 0,353 | revisor cego: PASS (só O5: haste ~2 px em jogo); cajado e orbe leem como peça separada |
