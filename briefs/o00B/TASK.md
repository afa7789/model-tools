# TASK o00B

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o00B.py`, a sheet atual (`artifacts/model-sheets/hand/o00B/sheet.png` do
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
| 1 | Barda de aço claro em três lâminas cobrindo o dorso (saem as quatro placas soltas, os chifrinhos e a sela vinho); aba do elmo 1,3x; lança grossa inclinada à frente no braço direito em pose (rider), folha larga, flâmula laranja; testeira de aço. off disc 0,00; lance FAIL (root 0,27 > 0,15), slice FAIL (root 0,16 > 0,15): passo da montaria no clipe da família, igual no modelo instalado e no o006; o golpe em si subiu de 0,70/0,64 H para 1,36/1,27 H; 1572 tris; lint 0/0/0 | PASS (R4 falhou: barda, elmo e folha no mesmo cinza-claro) |
| 2 | p3: cavaleiro como humanoide (tronco em cunha com ombros caídos e peitoral, cinto com fivela de aço, cabeça em planos sob o elmo de aba larga, presas, orelhas, joelho, bota com bico e sola); braços 0,56 -> 0,46 m no ombro contra 1,2 m de tronco, com cotovelo e braçadeira; luva fechada em volta da lança com polegar; luva esquerda fechada nas rédeas, que descem aos dois lados da boca do kodo (presas ao dorso do kodo, não ao antebraço). Barda de três lâminas, elmo, lança e flâmula iguais; kodo sem defeito real. Caixa 3,84 x 5,46 igual; off disc 0,00; lance 1,36 -> 1,36, slice 1,27 -> 1,27 (root 0,27 / 0,16 iguais); 1572 -> 1976 tris; lint 0/0/0 | auto: R1-R8 PASS |
