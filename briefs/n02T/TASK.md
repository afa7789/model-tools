# TASK n02T

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02T.py`, a sheet atual (`artifacts/model-sheets/hand/n02T/sheet.png` do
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
| 1 | pose fwd: besta com arco claro e virote em chamas nas duas mãos (braços por joints); sem pá, balde e forcado; capuz e manto laranja-queimado, máscara creme, túnica cáqui escura, barril chumbo-petróleo com cintas claras (fica), sem preto; off disc 0,10; gate throw PASS; 872 tris | sem revisor |
| 2 | besta 1,5x mais grossa, chama maior; off disc 0,13; gate throw PASS; 872 tris | sem revisor (olho do builder: besta curta, capuz perto do vermelho do disco) |
| 3 | besta mais longa (passa do focinho da máscara), capuz mais amarelado (0xDE741A); off disc 0,15; gate throw PASS (2,05 H, mas o golpe brandia a besta inteira até o chão); 872 tris | PASS 7/8 (R7: ombros retos em 1a, barril cilindro) |
| 4 | `hand="R:-"`: o arremesso é da mão direita livre e a besta fica nivelada na esquerda, igual ao par `n02S`; pose de descanso idêntica (review.png byte a byte igual ao aprovado); off disc 0,15; gate throw PASS (1,09 H); 872 tris | vale o PASS da 3 (imagem idêntica) |
| 5 | p3: mangas mais finas (atirador, não bruto: 0,20 a 0,15; 0,17 a 0,13), luva com punho, mitene fechada na coronha e polegar (as duas mãos), fivela, duas bolsas no cinto e bandoleira sobre o manto; cilindro das costas mantido; off disc 0,15; gate throw PASS 1,09 H; mesh_lint 0/0/0; 984 tris | sem revisor (julgado pelo builder) |
| 6 | p3 r2 (revisor cego: R7): cintura fina (0,30) com cinto justo e saia que abre para baixo, manto em duas quedas (ombros caídos, topo 0,22); cilindro das costas mantido; off disc 0,15; gate throw PASS 1,09 H; mesh_lint 0/0/0; 1012 tris | aguardando revisor |
| 7 | p3 r3 (R7): queda do ombro do pescoço até por fora do braço (sem degrau), manto mais estreito, cintura 0,26 e cinto justo; capuz afina para o focinho, máscara em cunha, orelhas em ponta; cilindro das costas mantido; off disc 0,15; gate throw PASS 1,06 H; mesh_lint 0/0/0; 1052 tris | aguardando revisor |

## Leva sequencial (2026-11-20)
1o julgamento em jogo (ficha corrigida: besta de virote em chamas, não pá/forcado): 1 PASS e 1 FAIL M3 (besta e virote finos). r1: arco da besta 1,4x, virote em chamas 1,3x. Revisor: PASS (só O5). Pegada 0,301 -> 0,306.
Comparação cega final (ciclo + folha): o ANTES ganhou (o arco cinza-claro lê arco; o mais grosso virou bloco branco). Revertido ao modelo anterior (script de 35f9f36^).
