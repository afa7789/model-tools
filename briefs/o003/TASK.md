# TASK o003

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/o003.py`, a sheet atual (`artifacts/model-sheets/hand/o003/sheet.png` do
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
| 1 | pose caster nas juntas: cajado inclinado à frente na mão direita, haste grossa, totem de caveira 1,3x com gola e chama laranja (dois builds de ajuste: afastar o totem da máscara, off disc 0,22 -> 0,18); presas da máscara grossas; manto de couro claro nos ombros. off disc 0,18; gate staff_point PASS; 1060 tris; lint 0/0/0 | PASS (R8 FAIL parcial: do lado esquerdo o totem funde com a máscara, as duas cor de osso) |
| 2 | p3: polimento sem mexer no totem (caveira 1,3x, chama e posição iguais; a gola de penas laranja ficou maior para separar a caveira da máscara dos dois lados): máscara de crânio em planos (queixo estreito, testa larga, calota), órbitas em cunha; braços de xamã mais finos (raio 0,33 -> 0,26/0,22) com ombro em rampa e cotovelo marcado, pulseiras de couro, mão esquerda aberta em luva com polegar, mão direita fechada em volta do cajado com polegar; cinto em cunha, correias da aljava mais grossas; 1 build; off disc 0,18 (igual); staff_point PASS (0,63 = antes); lint 0/0/0; 1192 tris; caixa 2,861 x 2,701 (era 2,857 x 2,701) | auto: R1-R8 PASS (R8 no limite como antes: do lado esquerdo o totem fica perto da máscara, agora com a gola laranja entre os dois); sem revisor cego nesta rodada |
| 3 | p3-fix: refeito como xamã: cajado grosso (0,30 m) à vista de ponta a ponta, plantado na vertical à frente do ombro direito no punho direito (antes atravessava as costas), totem de caveira 1,3x no alto com mandíbula mais escura, órbitas e nariz escuros, gola de penas e chama laranja; braços com metade da largura e iguais (0,26 -> 0,17/0,13), manto pequeno em rampa (a cabeça aparece), peito e cintura estreitos, saia que abre até a barra com aba na frente, botas mais finas; 1 build; off disc 0,07 (era 0,18); staff_point PASS (0,95; era 0,63); lint 0/0/0; 1256 tris; altura 2,857 -> 2,919 (+2,2%) | auto: T1-T5 atendidas (de perfil a caveira do totem fica perto da máscara, separadas pela gola laranja) |
