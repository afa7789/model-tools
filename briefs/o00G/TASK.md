# TASK o00G

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o00G.py`, a sheet atual (`artifacts/model-sheets/hand/o00G/sheet.png` do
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
| 1 | Pose caster: cajado grosso inclinado à frente na mão direita; estandarte vermelho em forquilha dourada (caixa); faixa diagonal larga; carvão-vinho no lugar do preto. off disc 0,02; cast_shoot PASS; 820 tris | FAIL (R4 pouco valor; R7 estandarte retângulo e ombro em bloco) |
| 2 | Calota creme no topo da cabeça, ombros um tom acima em cunha, barriga afinando, calça e botas mais escuras, estandarte em cunha pendendo de travessa dourada fina com ponteira, cajado 0,15. off disc 0,02; cast_shoot PASS (0,70 H); 844 tris; lint 0/0/0 | PASS (R8 falhou: estandarte pequeno no lado do time vermelho) |
| 3 | p3: estandarte refeito: pano vermelho-sangue largo (0,9 x 1,2 m, o dobro da área vista de perfil) pendendo de travessa dourada num mastro curto com ponteira, dobrado no mastro em duas abas (a da frente a 38 graus do plano de perfil, a de trás a 70, para fora): perfil dos dois lados, frente e diagonal veem sempre a face de uma aba, com losangos e barra dourados (não some sobre o disco vermelho: 3c/3e); braços de conjurador mais finos (raio 0,33 -> 0,27/0,23) com ombro em rampa, cotovelo marcado e antebraço que afina; mão esquerda em luva com polegar, mão direita fechada em volta do cajado; máscara em cunha, órbitas em cunha, cinto de couro com fivela dourada, tronco um pouco mais afinado na barriga; 4 builds (pano plano a 25 e a 38 graus ficava de fio numa diagonal: dobrado em duas abas; o 1o passava 4% à frente); off disc 0,02; cast_shoot PASS (0,73; era 0,70); lint 0/0/0; 1104 tris; caixa 3,210 x 2,627 (era 3,220 x 2,616) | auto: R1-R8 PASS (R8: estandarte com borda dourada lê em 3b e 3c); sem revisor cego nesta rodada |
| 4 | p3-fix: refeito como conjurador: de pé e reto, tronco estreito (ombro 0,72 -> 0,60, cintura 0,40 -> 0,36), pernas mais longas (quadril 0,98 -> 1,08) com joelho, braços finos e iguais (0,27 -> 0,20/0,15); cajado grosso (0,34 m) plantado na vertical à frente do ombro direito, de ponta a ponta, com ponta de lança dourada; estandarte = pano vermelho mais alto que largo (0,8 x 1,16 m) pendendo da travessa acima dos ombros, barra rasgada em duas pontas douradas, a 45 graus; valor: colete de couro escuro, braços verdes, máscara creme 0xD9CBA8 (era quase branca); caldeirão 20% menor, bojudo, com aro de latão fosco e tampa pequena vermelho-escura (não lê mais tambor vermelho e dourado); 1 build; off disc 0,04; cast_shoot PASS (0,68; era 0,70, ataque à distância: basta 0,10); lint 0/0/0; 1060 tris; altura 3,220 -> 3,209 | auto: T1-T5 atendidas |

## Leva sequencial (2026-11-20)
Precisa ler a 22 px: xamã orc com o estandarte vermelho-sangue no alto do cajado.
Falha (2o revisor, M3): cajado na vertical, visto de cima vira um toco perto do pé e um borrão vermelho/dourado sobre o corpo.
Mudança: cajado inclinado ~25 graus para a frente (topo 1,3 m à frente do corpo), travessa e pano 1,35x maiores e mais grossos, sem os triângulos dourados da barra.
| seq | tentativa descartada: cajado inclinado ~20 graus para a frente com pano 1,35x. cast_shoot PASS; pegada 0,317 -> 0,366 (+15%) | comparação cega antes x depois: o ANTES ganhou claramente (o cajado na vertical projeta uma diagonal longa na câmera de partida; inclinado para a frente ele encurta e o pano funde no tronco). Script revertido |
