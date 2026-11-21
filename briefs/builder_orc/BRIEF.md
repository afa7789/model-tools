# BRIEF builder_orc: Orc Peon Builder (Orc)

## Na partida
- Altura: 1.50 u = ~33 pixels de jogo (~45 px a 720p). `UNIT_HEIGHT=1.5` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.16 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `tool_hammer+tool_chop`; nota: mallet overhead
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 1] Canga de couro em faixas com borda clara sobre os ombros (ícone); malho mantido acima da cabeça  
  Veredito: manter

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): canga de couro em faixas (couro escuro / borda creme / couro claro / borda creme) sobre os dois ombros, e o malho de cabeça de ferro claro atravessado no ombro, com a cabeça atrás e acima da cabeça do orc
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele carvão quente 0x4C4245 (no lugar do preto 0x211E1F) / couro ferrugem 0x7A3E26 e 0xA9653F / ferro claro 0xA39A98; topo claro: gorro de couro claro e bordas creme 0xE6C690 da canga; acento: lâmpada de lente laranja 0xFF7A1A na testa do gorro (e o balde em brasa no quadril); pés carvão escuro 0x352E31
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família): braço direito dobrado segurando o cabo à frente do ombro, malho deitado sobre o ombro direito apontando para trás e para cima; braço esquerdo solto; tronco reto
- Locomoção visível (pernas, rodas, asas): duas pernas grossas à mostra sob a tanga curta
