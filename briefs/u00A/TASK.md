# TASK u00A

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u00A.py`, a sheet atual (`artifacts/model-sheets/hand/u00A/sheet.png` do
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
| 1 | capa de chuva em oleado verde-petróleo (era marrom), capuz um tom acima; pose caster: cajado inclinado à frente na mão direita, lanterna verde grossa acima do capuz; mão esquerda pendendo; off disc 0,08; gate staff_point PASS, cast_shoot PASS; mesh_lint 0/0/0; 920 tris | PASS (R1 a R8; ressalva: petróleo com pouco contraste no disco azul) |
| 2 | rodada 3 (p3d): conjurador de pé com o cajado plantado (a ponteira flutuava a 0,3 m atrás do corpo: agora no chão ao lado do pé direito, haste a 7 graus do prumo, lanterna acima do ombro direito); punho fechado com polegar no cajado, mão esquerda aberta com polegar, mangas mais finas; off disc 0,04 (era 0,08); gate staff_point PASS, cast_shoot PASS; mesh_lint 0/0/0; 1044 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 3 | revisor cego r1 FAIL (R4): pés e tornozelos escuros, barra escura mais alta, capuz um tom acima; off disc 0,04; gate staff_point PASS, cast_shoot PASS; mesh_lint 0/0/0; 1084 tris | aguarda nova revisão |
| 4 | revisor cego r2 FAIL (R8 nada lia como esqueleto): caveira maior e clara à frente na boca do capuz com órbitas escuras, mangas curtas com antebraços de osso à mostra; resto igual; off disc 0,04; gate staff_point PASS, cast_shoot PASS; mesh_lint 0/0/0; 1148 tris | aguarda nova revisão |

## Leva sequencial (2026-11-20)
1o julgamento em jogo: 2 revisores FAIL (M2 máscara de gás ilegível; M3 haste < 3 px). r1: haste 1,45x em madeira clara, filtro da máscara 1,3x. Revisor: PASS (só O5, haste ainda fina no tamanho real). Pegada igual (0,219).
