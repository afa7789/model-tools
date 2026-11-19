# TASK o002

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o002.py`, a sheet atual (`artifacts/model-sheets/hand/o002/sheet.png` do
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
| 1 | pose fwd (machado nivelado à frente nas duas mãos, juntas arm/forearm no cotovelo e punho); capuz pontudo e gola larga rasgada em ferrugem (era preto); machado 1,5x de cabo grosso e lâmina larga deitada com fio creme; botas/cinto em carvão; lampião âmbar no topo da mochila (acento), fenda dos olhos acesa; off disc 0,12; 1100 tris | sem revisor (olhei eu: gola engolia o corpo, machado curto) |
| 2 | gola menor (ombros verdes à vista), machado mais longo à frente e pomo mais atrás (equilíbrio no disco); off disc 0,18; chop PASS (2,41), slice_horizontal PASS (2,26); lint 0/0/0; 1100 tris | PASS 7/8 (R7 FAIL: ombros e cabeça quadrados em 1a; notas: lampião pequeno; os dois pontos claros ao lado da cabeça são as presas do concept, não chifres) |
| nota | altura da caixa: 2,874 m instalado -> 2,911 m (corpo, TOP e juntas iguais; o instalador recalcula scale). clips.png: chop e slice_horizontal leem como machadada a partir da pose de duas mãos. Ícone: capuz com gola rasgada bate | |
