# TASK o00F

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/o00F.py`, a sheet atual (`artifacts/model-sheets/hand/o00F/sheet.png` do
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
| 1 | capa de ombros larga com barra rasgada e remendos ocre POR CIMA do cilindro (que fica); capuz fundo pontudo cobrindo a cabeça; amuleto-olho laranja com aro dourado no peito; cajado-funil passa para a mão direita, inclinado à frente (caster nas juntas); corpo carvão no lugar do preto, capuz claro. off disc 0,06; gate cast_shoot PASS; 988 tris; lint 0/0/0 | PASS (R8 FAIL parcial: amuleto pequeno de perfil na linha 3; palpite cego = bruto/conjurador) |
| 2 | p3: braços de conjurador: 0,68 -> 0,46 m no ombro contra 1,3 m de tronco, cotovelo marcado, antebraço fino com pulseira ocre; mão direita fechada em volta do cajado com polegar (cotovelo direito recuado: antebraço 0,30 -> 0,46 m); pernas em duas cunhas com joelho, bota de cano dobrado, bico e sola; túnica com saia em três panos de barra macia; cinto em cunha com fivela dourada; remendos em cunha (eram caixas); cajado em cunha. Capa, capuz, amuleto, cilindro e funil iguais. Mão esquerda menor com polegar: cast_shoot 0,61 -> 0,58 (a medida do golpe segue a forma da mão livre); off disc 0,06; 1232 tris | auto: portão caiu |
| 3 | p3: mão esquerda de volta ao punho grande de orc de antes, com polegar curto dentro do vulto (montagens só de portão no scratchpad: polegar saliente = 0,28; punho antigo = 0,61). Caixa 3,11 x 2,56 -> 3,09 x 2,56; off disc 0,06; cast_shoot 0,61 -> 0,61 PASS; 1232 tris; lint 0/0/0; clips: cajado na mão em idle/walk, tronco reto | auto: R1-R8 PASS; a capa larga ainda dá volume de bruto vista de cima (identidade, não mexi) |
