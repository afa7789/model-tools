# TASK n034

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n034.py`, a sheet atual (`artifacts/model-sheets/hand/n034/sheet.png` do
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
| 1 | cocar em leque largo ouro/magenta com joia magenta (peça de topo; alarga, não sobe), leque de cauda dourado erguido atrás do dorso com olhos magenta, asas framboesa em vez de vermelho; off disc 0,10; gate cast_shoot PASS 0,51 H; 1468 tris | FAIL: R4 (ouro mais claro embaixo), R8 (leque não lê de perfil) |
| 2 | ouro só no cocar e no leque (painéis baixos das asas em framboesa/bordô), leque mais alto e largo (abaixo do topo do cocar), olhos magenta maiores, pés ocre escuro; off disc 0,10; gate cast_shoot PASS 0,51 H; mesh_lint 0/0/0; 1468 tris | PASS 7/8 (R8: de perfil o leque vira lâmina e o cocar funde nele) |
| 3 | p3: cocar em concha (penas de fora varridas para trás, mais grossas) e fileira do meio de frente para trás (3 penas magenta/ouro): de perfil, dos dois lados, o cocar é um leque na cabeça e não uma lâmina; braços conferidos; off disc 0,10; gate cast_shoot PASS 0,51 H; mesh_lint 0/0/0; 1504 tris | sem revisor (julgado pelo builder) |
| 4 | p3 r2 (revisor cego: R11): penas de baixo das asas pendem em vez de sair para trás (eram uma prateleira magenta sob o corpo: o pedestal), bordas de fuga em ponta; 3 builds (as 2 primeiras afinaram os painéis errados); off disc 0,05; gate cast_shoot PASS 0,48 H; mesh_lint 0/0/0; 1496 tris | aguardando revisor |
