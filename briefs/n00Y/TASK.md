# TASK n00Y

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00Y.py`, a sheet atual (`artifacts/model-sheets/hand/n00Y/sheet.png` do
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
| 1 | pose shoulder nas juntas (direita dobrada com a mão à frente do peito, esquerda pende); espada de ponta para baixo trocada por espada 1,4x deitada na ombreira direita a 30 graus, lâmina larga ciano com fio claro, motor carvão e escape no punho; aba do elmo 1,8x em creme com copa em cunha e coroa de 5 pontas grossas douradas; ombreiras em cunha (saem os discos); casaco ameixa; `hand="R:0.17,-1.8,1.05"` no build (a linha de data/hand_grip.tsv ainda descreve a pegada antiga). off disc 0,07; gate stab PASS (1,49 H), slice_horizontal PASS (1,66 H) (no HEAD: PASS 0,93 / 1,29); lint 0/0/0; 1024 tris | PASS 8/8 |
| 2 | p3: elfo esguio mas de armadura: quadril 0,95 -> 1,2 (pernas mais longas, botas altas com joelheira em cunha, bico e sola), tronco cintura 0,22 -> peito 0,31 -> ombros caídos (antes 0,27 -> 0,38), braços 0,17 -> 0,12/0,09 com braçal claro, luva em cunha + polegar, mão fechada no cabo + polegar; casaco com cintura e abas em sino até o joelho em dois valores, aberto na frente, fivela e bolsas (antes coluna reta); ombreiras em duas cunhas menores; gola mais estreita; elmo, coroa e espada iguais; ombro e braço direito 0,04 para dentro; caixa 2,98 x 2,30 (igual), largura 1,53 -> 1,35; off disc 0,07; stab 1,47 PASS (antes 1,49: PIOROU), slice_horizontal 1,66 PASS (igual); 1212 tris; mesh_lint 0/0/0 | autoavaliação: margem do stab caiu |
| 3 | p3: juntas do braço direito de volta ao que eram (SH_X 0,42, cotovelo e mão originais), ombreiras até 0,60/0,65, peito 0,33, cintura da espinha de volta a 1,5; stab continua 1,47 (arm 0,90, antes 0,89): a queda vem do quadril mais alto (o strike é medido a partir da raiz), não do braço; slice 1,66; off disc 0,07; 1212 tris | autoavaliação: forma PASS; margem do stab ainda 0,02 abaixo |
| 4 | p3: ponta da lâmina 0,08 mais longa (2,15 -> 2,23 a partir da mão) para devolver a margem com a geometria da arma; caixa 2,98 x 2,30 -> 2,98 x 2,37, largura 1,45; off disc 0,09; stab 1,52 PASS (antes 1,49), line 0,89, arm 0,91; slice_horizontal 1,71 PASS (antes 1,66), line 0,58; gap 0,018/0,019 (antes 0,027/0,022); 1212 tris; mesh_lint 0/0/0; C901 ok | autoavaliação R1-R11 PASS; limite: corpo ameixa escuro com botas carvão continua escuro sobre a pedra (o topo creme e a lâmina ciano carregam a leitura) |
