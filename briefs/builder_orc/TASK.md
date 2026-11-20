# TASK builder_orc

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/builder_orc.py`, a sheet atual (`artifacts/model-sheets/hand/builder_orc/sheet.png` do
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
| 1 | pele em carvão quente (era preto chapado), pés mais escuros; canga de couro em faixas com bordas creme sobre os dois ombros (no lugar das ombreiras); ferramenta vira malho de cabeça de ferro claro com cabo grosso (0,22 m), mantido atrás e acima da cabeça; gorro de couro claro com lâmpada de lente laranja na testa (acento no alto); off disc 0,04; tool_hammer PASS (2,23), tool_chop PASS (2,27); lint 0/0/0; 1148 tris | PASS 8/8 (notas: cabo fino mas legível; canga menos visível no lado esquerdo; lâmpada some de costas) |
| nota | altura da caixa de descanso: 3,157 m instalado -> 3,202 m (a cabeça do malho fica 4,5 cm acima da lâmina antiga; corpo, TOP e juntas iguais; o instalador recalcula scale). clips.png: tool_hammer e tool_chop leem como marretada. Ícone (builder/orc.png): canga em faixas bate | |
| 2 | p3: mão de verdade no malho (punho fechado em volta do cabo com polegar por cima, pulso que afina; antes o antebraço acabava ao lado do cabo); braçadeiras em cunha e mais finas que o braço (raio 0,35-0,37 -> 0,31/0,25, faixa 0,33/0,30; os dois lados iguais), ombro em rampa sob a canga, cotovelo marcado; mão esquerda em luva com polegar; gorro em 2 planos (aba e calota), lâmpada da testa mais larga (0,32 -> 0,40 m, mesma altura), olhos em cunha; cinto em cunha com fivela de ferro; faces do malho chanfradas e contrapeso do cabo em cunha (saem a caixa e os prismas retos); 6 builds (lâmpada mais alta e contrapeso novo baixavam o gate em 0,02: corrigidos); off disc 0,04; tool_hammer PASS (2,23 = antes), tool_chop PASS (2,27 = antes); lint 0/0/0; 1280 tris; caixa 3,202 x 2,031 (era 3,202 x 2,023) | auto: R1-R8 PASS; fica como estava: o osso forearm.R aponta para baixo e a malha do antebraço sobe (realinhar re-chaveia os dois golpes); sem revisor cego nesta rodada |
| 3 | p3-fix: malho maior e mais claro (cabeça 0,62 x 0,80 m em ferro 0xC4BCB6, faces chanfradas), cabo grosso (0,34 m) em madeira clara 0xB98444 que passa por cima do ombro e por trás da cabeça (antes atravessava a cabeça) com a cabeça do malho atrás das costas; cabeça do orc em cunhas (mandíbula projetada, arcada da testa, crânio que afina), lâmpada da testa mais larga (0,50 m); canga em rampa com a ponta fina (sem laje quadrada), cintura mais fina, braços e braçadeiras que afinam (0,31 -> 0,27/0,20), mão esquerda em luva menor; 2 builds (no 1o o malho colava no corpo na silhueta); off disc 0,11; tool_hammer PASS (2,31; era 2,23), tool_chop PASS (2,34; era 2,27); lint 0/0/0; 1280 tris; altura 3,202 -> 3,249 (+1,5%) | auto: T2-T5 atendidas; T1 em parte (cabeça do malho 4 px; o cabo fica em 2 px, 0,34 m) |

## Leva sequencial (2026-11-20)
Como instalado: revisor em jogo FAIL M2 M3 O1 (malho some: em jogo a cabeça do malho fica sobre o muro cinza do castelo, na sombra). r1 só cor (ferro mais claro, gorro em couro claro próprio): sem diferença em jogo. r2: malho mais em pé (ponta 0,66,2,744,-1,104 -> 0,45,3,3,-0,75), cabeça 1,15x e toda clara, faces em ferro médio. Revisor (recorte largo, 420x420): PASS (só O5, bordas creme da canga finas). Comparação cega antes x r2: r2 (cabeça maior e clara, silhueta de malho). Caixa 3,25 -> 3,83 m (scale recalculada), pegada 0,348 -> 0,327.
