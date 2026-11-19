# BRIEF n00A: Satyr (Chaos)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: overarm javelin throw
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Máscara de caveira de bode em osso-creme com duas lentes escuras (hoje a máscara é cinza-escura, some no corpo preto)  
  Veredito: manter, sobe: na partida é um risco preto vertical de ~6 px de largura sobre pedra; máscara creme e dardo a 30° são o conserto certo
- [S, impacto 3] Chifres 1,5x em creme, curvados para trás; dardo 1,5x mais grosso, inclinado 30 graus à frente  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): máscara de caveira de bode em osso-creme com duas lentes escuras e chifres creme grossos curvados para trás (no topo, lê dos dois lados); dardo grosso com folha larga de aço claro saindo à frente
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pelo carvão-ameixa (saiu o preto) / osso-creme (máscara, chifres) / couro e cascos castanho-acinzentados; topo claro = máscara e chifres; acento = lenço laranja no pescoço e amarra laranja do dardo; lentes petróleo-escuro; cabo de madeira, folha em aço claro
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): fwd: as duas mãos no dardo (esquerda atrás junto ao quadril, direita à frente), dardo inclinado ~18 graus à frente e para cima, cabo passando atrás do quadril; tronco 4 graus (clipe). Estojo de munição saiu da mão e foi para o quadril de trás
- Locomoção visível (pernas, rodas, asas): duas pernas de bode (joelho à frente, canela para trás) com cascos claros
