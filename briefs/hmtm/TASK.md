# TASK hmtm

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/hmtm.py`, a sheet atual (`artifacts/model-sheets/hand/hmtm/sheet.png` do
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
| 1 | tripulante grande em cáqui com capacete de aço claro (sai o rosa-pêssego e o topete/barba laranja); projétil deitado erguido nos braços, ogiva 1,3x vermelho-alaranjada; calça azul do segundo tripulante -> cáqui escuro; furo do tubo em carvão | não enviado: no perfil a ogiva ficava na frente do tubo, não acima |
| 2 | projétil mais alto (y 1,98) | não enviado: ainda sobre o tubo no perfil |
| 3 | projétil levado para o eixo do tubo, à frente do tripulante: no perfil da câmera fica acima do tubo. attack_gate PASS no GLB final (strike 0,50 H, no limite), mesh_lint sem degeneradas | PASS 8/8 (R6 marginal: a ogiva perde força sobre o disco vermelho) |
| 4 | p3: só os dois tripulantes e o projétil (tudo no hull; tubo, carro e rodas intocados): capacetes Brodie em planos (aba larga caída com borda um tom abaixo, copa em dois degraus), pernas com sola, biqueira em cunha, cano, joelho e coxa; grande: cinto com fivela, alças do avental em X nas costas, braços com ombro, dobra da manga, antebraço que afina, mãos fechadas pelos lados do projétil com polegar por cima; pequeno: cinto com fivela, ombreiras de aço, cotovelo, punho fechado no cabo, cabeça do martelo facetada com cinta de aço (era caixa); R6: projétil com estojo de latão, corpo de ferro, COLAR CLARO e ogiva vermelha (o colar solta a ogiva do disco vermelho). off disc 0,18; attack_gate keyed_recoil strike 0,50 H PASS; caixa 2,16 x 2,23 (colar e sola passavam 0,01 da caixa); 2364 tris | autoavaliação: R1-R8 passam; caixa 1% mais alta |
| 5 | p3: colar e ogiva com raio 0,17 e sola 1,5 cm acima: caixa de volta a 2,14 x 2,23. off disc 0,18; attack_gate keyed_recoil strike 0,5015 H line 0,98 root 0,130 PASS (idêntico ao antes: nada no osso head mudou); 2364 tris | autoavaliação: R1-R8 passam (R6: colar branco + ogiva lê em 3c/3e sobre o vermelho; máquina sem defeito real, intocada); sem revisor cego nesta rodada |
| 6 | p3-fix: só paleta no tubo e no carro (nada novo no osso head): aço do tubo mais claro (959BA2), aros escuros mais claros, furo em cinza médio (55585E) no lugar do quase preto, carro mais claro; solas com tom próprio; segundo tripulante afastado do primeiro (x -0,45 -> -0,62, z -1,15 -> -0,98) e diferente dele: gibão de couro ferrugem, chapéu de ferro escuro com faixa dourada, sem as ombreiras gordas. 1 build. off disc 0,18; attack_gate keyed_recoil strike 0,5015 H root 0,130 PASS (idêntico); altura 2,14 -> 2,14; largura 2,02 -> 2,17; 2348 tris | autoavaliação T1 met, T2 met (tripulantes), T3 met, T4 met (boca deixou de ser disco preto), T5 met no limite (ogiva vermelha com colar claro; sobre o disco vermelho o colar é o que lê) |
