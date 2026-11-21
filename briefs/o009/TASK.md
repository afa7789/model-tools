# TASK o009

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o009.py`, a sheet atual (`artifacts/model-sheets/hand/o009/sheet.png` do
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
| 1 | papel rider (juntas dos braços do cavaleiro seguem cotovelo e punho modelados); fuzil trocado por lança de arremesso grossa com ponta lima envenenada à frente (acento) e penas no contrapeso; crânio-elmo 1,3x com tufo no eixo; mão esquerda na juba; garras em vinho escuro (era quase preto); membranas um pouco mais claras e alaranjadas (longe do vermelho de time); 2 renders; off disc 0,02; shoot PASS (ranged); lint 0/0/0; 1660 tris | PASS 8/8 (nota: no disco vermelho a asa ferrugem perde contraste, crânio creme e silhueta separam) |
| 2 | tufo do crânio-elmo em amarelo 0xF4C41E (como no ícone; era creme); altura da caixa 4,746 m = modelo instalado; off disc 0,02; shoot PASS; lint 0/0/0; 1660 tris. clips.png: o arremesso lê; ATENÇÃO coordenador: a arma agora é lança, o clipe continua shoot e a nota de unit_anim.tsv ainda diz fuzil | PASS 8/8 (ressalvas: asa ferrugem com menos contraste no disco vermelho; tufo amarelo se perde a 14 px; lança 1 a 2 px, a ponta lima aparece) |
| 3 | p3: cavaleiro como humanoide (tronco em cunha com ombros caídos, colete aberto no peito, cinto com fivela, queixo e maçãs sob o crânio-elmo, presas, joelho, bota com bico); braços 0,54 -> 0,40 m no ombro contra 1,04 m de tronco, com cotovelo e braçadeira; punho direito fechado em volta da lança com polegar, mão esquerda fechada na juba. Crânio-elmo, tufo amarelo, lança de ponta lima e wyvern iguais (sem defeito real). Caixa 4,75 x 6,81 igual; off disc 0,02; shoot 0,32 -> 0,32 PASS; 1660 -> 2104 tris; lint 0/0/0 | auto: R1-R8 PASS (a 14 px o cavaleiro mal muda: ganho só de perto) |

## Leva sequencial (2026-11-20)
Precisa ler a 14 px: wyvern de asas de morcego ferrugem com cavaleiro de crânio-elmo e lança de ponta lima.
Falha (revisor, M3 + O4): haste escura de 0,26 m (menos de 1 px) funde no corpo; asas e corpo no tom do chão marrom.
Mudança: haste clara de 0,4 m e ponta lima maior; asas em ferrugem mais vivo e claro, corpo areia mais claro. (A tentativa p3 revertida refazia o cavaleiro: não repetida.)
r1 (haste clara 0,4 m, ponta lima maior, asas ferrugem vivas, corpo areia claro): revisor cego em jogo PASS (só O5: pontas das asas, cauda e patas finas). Fica instalado. Pegada 0,567 -> 0,571.
