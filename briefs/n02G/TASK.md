# TASK n02G

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02G.py`, a sheet atual (`artifacts/model-sheets/hand/n02G/sheet.png` do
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
| 1 | Pose fwd: lança grossa nivelada nas duas mãos (antes nas costas); pano de cabeça laranja grande com ponta longa para trás; capa petróleo no lugar do preto; rede creme sobre ombros e costas; caveira 1,5x. off disc 0,04; throw PASS (1,63 H); 984 tris; lint 0/0/0 | PASS (R4 falhou: valor uniforme, pernas pouco escuras) |
| 2 | p3: R4 (valor): coxas verde-escuras, canelas 0x2F5444, pés 0x243E36 (pernas bem abaixo do tronco), topo do pano de cabeça um tom acima (0xF59448); mãos grandes fechadas na lança nos dois punhos com polegar (antes o antebraço atravessava o cabo); braços em duas cunhas com cotovelo (0,34 -> 0,32 m no ombro), pernas com joelho e pé de dois dedos; cabo em cunha com conto de ferro, amarra e cinto em cunha, fivela. Pano laranja, rede creme, máscara, capa e juntas iguais. off disc 0,04; throw 1,60 (pés 5 cm abaixo do chão aumentaram a altura medida); 1188 tris | auto: portão caiu |
| 3 | p3: pés levantados ao chão (duas montagens: 1,62 e 1,63). Caixa 2,91 x 2,84 -> 2,90 x 2,84; off disc 0,04; throw 1,63 -> 1,63 PASS; 1188 tris; lint 0/0/0; clips: as duas mãos na lança em idle/walk | auto: R1-R8 PASS (R4: topo creme e laranja claro, pernas escuras) |

## Leva sequencial (2026-11-20)
Precisa ler a 22 px: troll de pano laranja na cabeça com uma lança de arremesso.
Falha (revisor, M3 + M5): cabo escuro de 0,2 m (menos de 2 px) some no chão marrom; braços do mesmo verde do tronco, o do arremesso parece solto sob o pano.
Mudança: cabo claro com 0,3 m, folha maior; braços um tom mais claros que o tronco e bola de ombro presa ao tronco. (A tentativa p3 revertida mexia em pernas, mãos e cinto: não repetida.) r2: lança levada ao lado do corpo na mão esquerda (x 0,74), nivelada; mão direita livre à frente.
| seq | leva sequencial: r1 cabo claro de 0,3 m e folha maior, braços um tom mais claros com bola de ombro no tronco (revisor: M5 passa, M3 FAIL: cabo escondido sob o corpo); r2 lança ao lado do corpo (comparação cega: perdeu por pouco para o antes). Fica o r1. throw PASS; pegada 0,241 -> 0,242 | comparação cega antes x r1: r1 melhor por pouco (braços presos; a lança lê lâmina curta). NÃO aprovada: M3 |
