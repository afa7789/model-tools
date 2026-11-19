# TASK n00J

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00J.py`, a sheet atual (`artifacts/model-sheets/hand/n00J/sheet.png` do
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
| 1 | pose shoulder nas juntas (punho direito à frente do ombro, marreta deitada no ombro direito, para trás e para cima); marreta 1,3x (0,34 x 0,64, cinza-clara, cinta de ferro) e cabo 0,09; corpo de azul vivo para violeta-índigo (0x6A3FB0 / 0x7B4CC4), crânio violeta claro 0x9A6EE0; espinhos da cabeça e das costas 1,3x mais grossos em aqua 0x3CF0B4; olhos amarelos; `hand="R:-0.35,-1.76,0.88"` no build. off disc 0,06; gate jump_chop PASS (1,77 H), stab PASS (1,33 H); lint 0/0/0; 1260 tris | PASS 7/8 (R8 parcial: os três espinhos leem como 1 a 2 no tamanho real; cabo fino; contraste sobre o disco azul é o mais fraco mas lê) |
| nota | altura da caixa 2,923 m -> 2,924 m. clips.png conferido. Cinta de ferro na marreta é a única peça nova. Ícone (unit/n00J.png): corpo cinza-esverdeado com barbatana e olho violeta; o violeta do corpo aproxima do ícone, espinhos aqua diferem da barbatana violeta | |
| 2 | p3b (acabamento): os mesmos braços finos em cunhas do n00I (ombro 0,17, cotovelo 0,115, punho 0,09), mão esquerda palmada aberta, direita em punho fechado no cabo; marreta 1,3x com faces chanfradas e a cinta de ferro; pesos de pedra do cinto em cunha presos à corda. Violeta, espinhos aqua e pose shoulder iguais. off disc 0,06; gate jump_chop PASS (1,75 H), stab PASS (1,33 H); mesh_lint 0/0/0; 1540 tris | sem revisor nesta rodada (coordenador) |
| 3 | p3b r2 (revisor: violeta derrete no disco azul, bloco compacto): paleta para violeta-magenta mais claro (tronco 0x9C48B4, membros 0xAE5EC6, crânio orquídea 0xCC88E2; espinhos aqua iguais); marreta mais alta e reta para trás, solta do corpo (AIM 0,0/0,6/-1; hand R:0,-1.76,1.06). off disc 0,06; gate jump_chop PASS (1,76 H), stab PASS (1,28 H); mesh_lint 0/0/0; 1540 tris | revisor cego r1 FAIL -> r2 a rever (coordenador) |
