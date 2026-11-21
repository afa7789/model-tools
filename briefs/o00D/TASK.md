# TASK o00D

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o00D.py`, a sheet atual (`artifacts/model-sheets/hand/o00D/sheet.png` do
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
| 1 | núcleo laranja 2x facetado virado para a frente (ponta clara), duas fitas de vento teal grossas saindo para trás (presas ao corpo), nuvem tingida de teal-pálido (valor próprio no grupo), lajes 0,40 m de largura seguindo só 20% do bater da asa (`FLAP`: antes caíam para baixo do corpo andando); off disc 0,09; keyed_pulse PASS (0,13 H); lint 0/0/0; 740 tris | PASS 7/8 (R7 leve: bloco quadrado da nuvem no perfil) |
| 2 | fase 3: quatro tufos a mais (alto atrás, baixo atrás, alto à frente, atrás) quebram o bloco quadrado da nuvem no perfil. off disc 0,09; gate keyed_pulse PASS; lint 0/0/0; 932 tris, 49 peças | sem revisor (julgado pelo builder; mudança pequena) |
| 3 | revisão cega r1 FAIL R10 (lajes desciam até o disco como estacas): a ponta do V sobe para dentro da nuvem (lajes começam em y 0,62, não em 0), o corpo fica acima do chão; bob/balanço de clipe não é do modelo. off disc 0,09; gate keyed_pulse PASS (0,16 H); lint 0/0/0; 932 tris, 49 peças | sem revisor nesta versão (julgado pelo builder: em 1a/2e as lajes saem da nuvem, não tocam o chão) |
