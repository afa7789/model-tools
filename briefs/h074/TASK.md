# TASK h074

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h074.py`, a sheet atual (`artifacts/model-sheets/hand/h074/sheet.png` do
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
| 1 | halo dourado (aro de 10 segmentos, tubo 0,3 m), tabardo branco-osso com cruz e barra douradas, armadura clara, montante 1,4x de lâmina larga no ombro esquerdo (30 graus), braço esquerdo dobrado via joints | FAIL R1 (lâmina quase horizontal lê como estocada para trás; halo tampa a cabeça) |
| 2 | lâmina a 56 graus, punho mais baixo e à frente, halo 25% menor e recuado. 1080 tris | PASS 8/8 (R1, R3, R8 no limite) |
| 3 | halo com tubo de 8 lados, 0,3 m entre faces (era 0,26); 1160 tris; attack3 (spin_2h) falha no attack_gate com a pose nova (3 tentativas de `hand=` sem resolver) | PASS (R8 falha: o halo lê como elmo dourado, o furo quase não aparece) |
| 4 | conferência do gate (builder desert-b, 2026-11-19), sem mudança no script: no script de `a90afb9` (antes do piloto) spin_2h passava (1,04 H), no atual reprova (0,39 H). Causa: o gate nunca mediu o giro (a ponta não para 2 quadros durante a volta); antes ele contava a volta ao descanso (quadros 26-32), que terminava com a lâmina à frente da raiz; na pose shoulder o descanso tem a lâmina atrás da raiz e essa volta deixa de contar. O giro em si continua (varredura nivelada de ~4 m nos quadros 15-20). Não há conserto no script sem desfazer a pose aprovada (`hand=` não muda onde o descanso fica); fica como artefato de medida do gate | sem nova revisão |
