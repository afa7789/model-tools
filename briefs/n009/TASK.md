# TASK n009

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n009.py`, a sheet atual (`artifacts/model-sheets/hand/n009/sheet.png` do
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
| 1 | pose fwd nas juntas (antebraços nivelados à frente, esquerda em guarda); elmo liso de ponta sem chifres, viseira em T vermelha larga que dobra para os lados; foice = cabo grosso + crescente 1,6x deitado à frente do peito, aço por dentro e fio creme por fora; ombreiras lisas (saem os espinhos de 0,1 m) com borda dourada grossa; paleta vinho-ameixa + elmo carvão-cinza (sai o preto); `hand="R:0,1,0.1"` (linha do cabo). off disc 0,17; gate slice_horizontal PASS (1,40 H), chop PASS (1,51 H) (no HEAD: PASS/PASS); lint 0/0/0; 980 tris | PASS 8/8 (nota: a viseira vermelha some sobre o disco vermelho em 3c; o corpo lê) |
| 2 | p3c: manoplas fechadas (direita no cabo), cotoveleiras e joelheiras douradas. off disc 0,17; slice_horizontal+chop PASS; tris 1204 | revisor cego p3: 1a FAIL (R3 crescente fino, R8, R10) -> crescente maior e mais grosso (off disc 0,19); 2a 9/10, só R10 (os 3 quadros amostrados caíram entre golpes). NÃO aprovada pela regra (R10 obrigatório) |
| 3 | p3c perna 2: cabo grosso com pomo e virola dourada ligando ao crescente. gates PASS; off disc 0,19; tris 1244 | R10 no ciclo: FAIL; 4a completa FAIL (R7 ombreiras em bloco, R10: brasa do FX embers@chest lida como peça solta, foice ao lado e não à frente do peito). NÃO aprovada (teto de 4) |

## Leva sequencial (2026-11-20)
Precisa ler a 22 px: guerreiro de elmo com viseira vermelha e foice em crescente clara à frente do peito.
Falha: as brasas do FX embers@chest formam um bloco laranja no peito (peça solta, cobre a viseira e a foice) e ficam para trás no avanço; crescente pequeno.
Mudança: FX vira `embers` de corpo inteiro (esparso) em assets/unit_juice.tsv do jogo; crescente maior (raio 0,68) e fio creme mais grosso, um pouco mais alto e para o meio do peito.
| 4 | leva sequencial: crescente maior (raio 0,68) e fio creme mais grosso; FX do jogo de embers@chest para embers de corpo inteiro. slice_horizontal+chop PASS; off disc 0,20; lint 0; pegada 0,386 -> 0,393 | r1 PASS (nenhum item falha) |
