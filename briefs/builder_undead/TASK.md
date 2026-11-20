# TASK builder_undead

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_undead.py`, a sheet atual (`artifacts/model-sheets/hand/builder_undead/sheet.png` do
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
| 1 | capuz cinza-escuro maior + pano escuro na boca, gancho 1,5x (0,23 m), cordão/broche verde; off disc 0,08; tool_pickaxe PASS; 840 tris | PASS 8/8 (fracos: bico do capuz em 1d, cordão em 3c) |
| 2 | p3: capuz com planos mais fortes (base estreita que abre até a aba, copa que fecha, bico grosso em cunha caindo sobre o rosto), cordão verde em cunha (base larga, face para cima) com uma borla de cada lado, braços magros de cultista (0,20 -> 0,17/0,12 no cotovelo) com manga em sino, mão em luva + polegar (a direita no cabo do gancho), pregas da túnica na barra macia, cinto em cunha com fivela, alças/tampa da caixa/selo afunilados, cabo do gancho afinando para cima; off disc 0,08; tool_pickaxe 1,50 PASS; caixa 2,76 x 1,07 (altura -1,1%, profundidade +2,6%); 964 tris | autoavaliação: verde lê dos dois lados (3b/3c); caixa mexeu, corrigir |
| 3 | p3: anel do cordão 0,03 para trás e meio do bico 0,025 acima para devolver a caixa: 2,77 x 1,04 (antes 2,79 x 1,04; altura -0,6%); off disc 0,07 (antes 0,08); tool_pickaxe strike 1,49 PASS (antes 1,49), move 1,39 (antes 1,38), gap 0,018 (igual); 964 tris; mesh_lint 0/0/0 | autoavaliação: R1-R8 PASS; cordão verde em 3b e 3c/3e; bico lê em 1b/1d como degrau à frente, ainda discreto (limite: a ponta não pode passar de z 0,60 sem mudar a caixa) |
| 4 | p3: mão direita na linha do cabo do gancho (luva 0,17 que o envolve, polegar atravessado na frente; antes a mão ficava ao lado do cabo); caixa 2,77 x 1,04; off disc 0,07; tool_pickaxe strike 1,49 PASS, move 1,39, gap 0,018 (iguais); 964 tris; mesh_lint 0/0/0 | autoavaliação: R1-R8 PASS; o topo do cabo ainda sobe por dentro da manga até o cotovelo (pontos do gancho congelados pelo portão) |

## Leva sequencial (2026-11-20)
Como instalado (captura larga ao lado do castelo): revisores 1 PASS (nenhum item) e 1 FAIL (M5: braço esquerdo creme some no manto creme, junta do braço do gancho fraca; O4 na sombra do castelo). r1: mangas em pardo um passo abaixo do manto (0xA08F6E), braço 1,2x (0,17-0,19 -> 0,2-0,21 no ombro). Revisor: PASS (nenhum item). Pegada igual (0,260).
