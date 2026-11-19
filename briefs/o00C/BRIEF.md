# BRIEF o00C: Lesser Elemental Of Wind (Elemental)

## Na partida
- Altura: 0.88 u = ~19 pixels de jogo (~26 px a 720p). `UNIT_HEIGHT=0.88` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~10% da altura dele (num bípede de 2,7 m: 0.28 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `shard`; ataque `keyed_pulse`; nota: per table; wind sprite
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 2] Lâminas do V em cinza-escuro 1,3x mais longas, abertas a 60 graus; chifre laranja mantido como acento  
  Veredito: manter: branco com chifre laranja lê bem; só as lâminas

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): duas lâminas em cinza-escuro abertas em V (60 graus, uma para trás e uma para a frente) saindo de uma nuvem branca, com o chifre/fita laranja por cima da nuvem
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): nuvem branca 0xD0D5DF em cima / cinza médio 0x8A93A3 embaixo; lâminas cinza-escuro 0x5A626B e 0x4A515A; topo e acento: fita âmbar-laranja 0xD6A24F por cima da nuvem; toco marrom atrás; sem azul nem vermelho de time, sem preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel e sem braços (família shard, idle = walk = voo): corpo-nuvem flutuando no vão do V, lâmina longa tombada para trás, a curta subindo para a frente: o V abre de perfil (o lado que a pista mostra)
- Locomoção visível (pernas, rodas, asas): flutua: as duas lâminas batem de leve como asas (20% do bater da família, para o V não se desfazer andando)
