# TASK n01O

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01O.py`, a sheet atual (`artifacts/model-sheets/hand/n01O/sheet.png` do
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
| 1 | Pose fwd: dois cutelos nivelados à frente, lâminas deitadas; crista em faixas creme e carmim; colete petróleo; boleadeira no punho esquerdo. off disc 0,16; throw PASS; 1128 tris | não enviada (lâminas brancas e largas liam como canos) |
| 2 | Lâminas mais estreitas e escuras, ombreiras lilás. off disc 0,16; throw PASS (0,83 H); 1128 tris | FAIL (R7 crista em mastro e ombro quadrado; R8 crista baixa, boleadeira ilegível) |
| 3 | Crista em leque até 3,18 m, ombreira em cunha caída, tronco afinando, cutelo com cabo curto e gume claro por fora, pesos da boleadeira 0,17 para fora do vulto; `hand=` diz que as lâminas apontam à frente (a boleadeira derrubava a medida: throw 0,61 H). off disc 0,15; throw PASS (1,17 H); 1128 tris; lint 0/0/0 | PASS (8/8) |
| 4 | p3: troll refeito magro e curvado como o n00V, sem tocar na crista, nos cutelos, na boleadeira nem nas juntas dos braços: braço 0,44 -> 0,32 m, cotovelo marcado, braçadeira de três faixas mais fina, punho grande fechado em cada cabo com polegar (o cabo passa 10 cm atrás do punho); ombreira em cunha menor; tronco em cunha inclinado à frente com lapelas e V do peito; cabeça em planos (nariz longo, sobrancelha, presas); pernas finas com joelho, pé de dois dedos em roxo-escuro (pés escuros); nó da faixa com duas pontas, tanga com barra macia; rede enrolada com duas amarras nas costas (enfeite: é o caçador de redes); pesos da boleadeira em gota (eram prismas). Quadril 1,22 e cintura 1,50: throw 1,16 (0,3% abaixo de 1,17); off disc 0,15; 1416 tris | auto: margem do portão caiu |
| 5 | p3: juntas do quadril e da cintura de volta (1,20 / 1,46). Caixa 3,43 x 2,11 -> 3,42 x 2,11; off disc 0,15; throw 1,17 -> 1,17 PASS; 1416 tris; lint 0/0/0; clips: mãos nos cabos, boleadeira fora do vulto | auto: R1-R8 PASS; separa do n00V por crista em leque, dois cutelos nivelados, boleadeira e colete petróleo |

## Leva sequencial (2026-11-20)
Precisa ler a 22 px: troll de crista creme e carmim com um cutelo em cada mão.
Falha (revisor, M5 + O6): as lâminas ficam deslocadas para fora do punho, com cabo fino escuro e braçadeira escura: leem placas soltas ao lado do corpo.
Mudança: lâmina no eixo do punho saindo da mão, punho maior, cabo mais grosso, braçadeira clara (o antebraço lê até a mão). r2: lâminas com 60% do comprimento (eram do tamanho do tronco), punhos mais à frente e antebraço de pele (uma faixa clara só) um pouco mais grosso.
| seq | tentativas descartadas: r1 lâmina no eixo do punho, punho maior, braçadeira clara (revisor FAIL M4, M5, O6: lâminas do tamanho do tronco); r2 lâminas a 60% e antebraço de pele (revisor PASS com nota de câmera na ficha; só O5). throw PASS nas duas | comparação cega antes x r2, sem nota: EMPATE (o antes lê mais cutelo, o r2 tem proporção melhor; nos dois a lâmina do quadril lê solta). Não é melhor: script revertido |
