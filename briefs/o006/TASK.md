# TASK o006

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o006.py`, a sheet atual (`artifacts/model-sheets/hand/o006/sheet.png` do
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
| 1 | papel rider; escudo vinho com aro escuro e umbo creme (era vermelho de time), deitado e erguido quase no eixo, acima e à frente da cabeça (lê dos dois lados; topo do modelo não subiu: 3,36 m contra 3,42 m); placas do kodo em aço claro; lança grossa (0,2 m) com ponta larga de aço claro; faixa da cabeça âmbar (acento, era vermelha); olhos do kodo âmbar; botas fora do preto; off disc 0,03; lance FAIL e slice FAIL só por root (0,36 e 0,22 > 0,15: investida da montaria no clipe da família, idêntico no modelo instalado e ao precedente h03B; strike 1,49 / 1,29, arm 0,82 / 1,25); lint 0/0/0; 1696 tris | PASS 8/8 (nota: acento âmbar pequeno, 1 a 2 px) |
| nota | altura da caixa: 3,438 m instalado -> 3,363 m (o escudo deitado fica mais baixo que o escudo em pé; corpo e juntas iguais). clips.png: lance e slice leem. Ícone (unit/o006.png) mostra rinoceronte cinza de chifre vermelho e cavaleiro de lenço vermelho, sem escudo: já não batia e continua não batendo com a peça de identidade (escudo vinho) | |
| 2 | p3: cavaleiro como humanoide: tronco em cunha com ombros caídos e peitoral, cinto com fivela âmbar; cabeça em planos (queixo, maçãs, crânio que afina) com topo um tom acima (0x86D866, era verde-escuro), ponta da faixa âmbar atrás, presas; braços em duas cunhas com cotovelo e braçadeira de couro (0,38 m no ombro contra 1,0 m de tronco, os dois iguais); punho direito fechado em volta da lança com polegar (antes um toco escuro ao lado do cabo); mão esquerda fechada numa alça atrás do escudo; joelho, bota de cano dobrado com bico e sola. Kodo: sela e arção em cunha (eram duas caixas); resto sem defeito real. Escudo, placas, lança e juntas iguais; sem rédeas (as duas mãos ocupadas). Caixa 3,36 x 4,11 igual; off disc 0,03; lance 1,49 -> 1,49, slice 1,29 -> 1,29 (root 0,36 / 0,22 iguais: clipe da família); 1696 -> 2112 tris; lint 0/0/0; clips: mão na lança em idle/walk/ataques | auto: R1-R8 PASS; cavaleiro já não é tronco em caixa com cabeça em cilindro |

## Leva sequencial (2026-11-20)
Clipe: o escudo era medido como arma da mão esquerda; no lance (stab_2h, duas mãos) o braço do escudo ia ao cabo da lança e a lança 'saía da mão'. H.build(..., hand="L:still;R"): escudo parado, só a direita golpeia. Gates iguais (lance 1,49 H, slice 1,29 H). Comparação cega da folha de clipe: depois. Revisor em jogo: PASS (nenhum item).
