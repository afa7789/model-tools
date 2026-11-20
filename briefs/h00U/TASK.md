# TASK h00U

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h00U.py`, a sheet atual (`artifacts/model-sheets/hand/h00U/sheet.png` do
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
| 1 | pose fwd nas juntas; saem a glaive-flecha vertical, a placa do antebraço direito e a garrafa das costas; estrela de 4 pontas em X ciano-clara com cubo dourado, deitada à frente nas duas mãos; ombros em cunha um tom acima; crista no elmo; braçais de latão. off disc 0,15; gate throw PASS (1,31 H); lint 0/0/0; 820 tris | sem revisor (auto-avaliação: de perfil só duas pontas aparecem e as mãos cobrem o cubo) |
| 2 | estrela em cruz (uma ponta à frente, duas para os lados), maior (raio 0,66) e mais à frente, as mãos na ponta de trás; cubo maior e mais alto; faixas turquesa da cinta para trás; ombros mais claros. off disc 0,13; gate throw PASS (1,55 H) (no HEAD: PASS 1,16); lint 0/0/0; 844 tris | PASS 8/8 (nota: na linha 3 a estrela lê mais como cruz de pontas finas) |
| 3 | p3: estrela com lâminas largas em losango deitadas (0,5 m de largura; as laterais estavam de pé, de canto) sobre um disco turquesa, cubo dourado, fio claro: lê como estrela dos dois lados (3b/3c); guerreiro esguio (tronco 0,46 -> 0,39, braços 0,21 -> 0,13, pernas em cunha, cano alto, bota com sola e bico, punhos fechados na ponta de trás, barra do casaco); `hand="L:-0.8,0.8,-0.05"` = a medida da estrela aprovada (com as lâminas largas a medida mudava e o gate caía para 1,15 H); juntas iguais; off disc 0,13; gate throw PASS 1,56 H (antes 1,55); mesh_lint 0/0/0; 1308 tris | auto: R1-R8 PASS |
| 4 | p3: lâminas um degrau mais escuras no mesmo matiz (vane 8FE6E6 -> 6FD6DA, fio D6F7F2 -> BDEFEC): a estrela larga não fica quase branca na linha 3; off disc 0,13; gate throw PASS 1,56 H; mesh_lint 0/0/0; 1308 tris | auto: R1-R8 PASS |
| pedido 2026-11-20 | glaive pela mão no cubo (o usuário: a estrela ficava DENTRO dele no arremesso): a esquerda segura o cubo com o punho fechado por cima, a estrela deitada (raio 0,66 -> 0,5, em X: nenhuma ponta aponta para o corpo) ao lado do quadril, para fora e à frente; a direita é punho vazio pendurado; idle/walk fwd -> shoulder; hand=L:0,1,0 (testadas fora, fora-frente, frente e dentro-frente: só frente e dentro-frente deixam a estrela fora do corpo, e frente alcança mais). Sobreposição de triângulos estrela x tronco/cabeça/pelve/coxas por quadro: nenhuma em throw, idle, walk, death e spell (a mais perto 0,13 m; antes a estrela entrava no peito nos quadros 1-2 e 17-21 do throw). Gate throw PASS 1,12 H (era 1,56 com a estrela maior); lint 0/0/0; off disc 0,09; pegada 0,307 -> 0,299 | cego antes/depois: o antes ganhou (estrela nova pequena e de canto); o usuário decidiu instalar mesmo assim (o problema era a estrela dentro dele) |
