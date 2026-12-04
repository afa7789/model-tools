# Padrão de geometria v2 (anti-blockout) e o que o piloto ensinou

Aprovado pelo usuário em 2026-12-04, depois do piloto Forma × Blender em 6 unidades (n000, hfoo, h06T, n017, n001,
n00I). Complementa `MODEL-IMPROVE-METHOD.md` (leitura na câmera de partida): aquele diz o que precisa ler a 20 px, este
diz como a malha tem de ser construída. Fila de refação por preço, das mais caras para as mais baratas (usuário, 2026-12-04): `tools/v2/queue.tsv`. Brief dado a cada agente:
`tools/pilot2/BRIEF.md`. Exemplos aprovados: `tools/pilot2/*_blender.py`.

## O padrão (palavras do usuário, resumidas)

Low-poly facetado continua. O que acaba é a cara de protótipo montado com cubos, cilindros e prismas.

1. **Geometria refinada**: contorno intencional, afunilamento, chanfro, espessura e volume de verdade.
2. **Conexões**: ombro, cotovelo, punho, joelho, tornozelo e pescoço parecem construídos (placas sobrepostas, peças de
   transição, juntas modeladas). Nada de primitivas se atravessando, nada de vão.
3. **Formas desenhadas**: superfícies curvas e angulares de propósito, assimetria controlada, placas, capacetes, armas e
   equipamento com desenho próprio. Nenhuma primitiva repetida.
4. **Identidade preservada**: facção, proporções, paleta e linguagem visual da unidade.
5. **Teste por peça**: parece modelada de propósito? as transições convencem? a silhueta é definida? está integrada?
   Peça que lê como cubo, cilindro ou prisma é redesenhada, não subdividida.

## Resultado do piloto

| | Blender (`hand_unit`) | Forma |
|---|---|---|
| 1º lugar em revisão cega (3 revisores, 6 unidades) | 5 | 1 (n001) |
| Tokens por unidade | ~130-150 mil | ~135-165 mil |
| Tempo por unidade | 13-14 min | 13-17 min |
| Rig, paleta, clipes | nativo | só via ponte para o Blender |

O original perdeu todos os votos. O salto veio do padrão, não da ferramenta. O Forma fica fora do pipeline; a ponte
(`tools/blender/forma_bridge.py`) e os scripts ficam como registro.

## O que aprendemos (vale para qualquer ferramenta de geração)

### Forma da malha
- **Massa = pele única, não pilha de prismas.** Tronco, coxa, antebraço: um loft por massa, com seções desenhadas
  (peito à frente, cintura recolhida), não troncos de cone empilhados.
- **Casco convexo de pontos desenhados** dá pedra, blindagem inclinada e bloco chanfrado em poucas linhas
  (`bmesh.ops.convex_hull`). Não faz forma côncava: arco de roda, lâmina em V e rebaixo saem de várias peças.
- **Corte por plano** (`bmesh.ops.bisect_plane`) dá fenda em cunha, chanfro grande e divisão de tom com tampa limpa.
- **Torno** (perfil ao longo de um eixo) resolve cano, roda, chaminé, capacete, cantil.
- **Três tons por faceta** (topo / lado / baixo, pela normal) mantêm os planos legíveis a 20 px sem textura.
- **Junta sobre o pivô**: uma massa centrada na articulação (ombreira, bola de cotovelo, rótula, colarinho da bota) em
  que o membro vizinho encaixa. É o que tira o vão nos clipes.

### Leitura no tamanho real (decide a revisão cega)
- Julgar primeiro nos tiles de tamanho real do `review.png`, depois de perto. Detalhe que vira ruído conta contra.
- **Poucas massas de cor, grandes e limpas.** Rede de frestas fina, muitos espigões pequenos, rebites, raios de roda e
  fivelas viram chuvisco. Menos peças, maiores.
- **Cor separa mais que forma.** O dragão do Forma ganhou só porque a membrana da asa é mais escura que o corpo: asa
  e corpo no mesmo tom viram uma mancha. Toda peça que precisa ler separada ganha valor próprio.
- **Acento não pode roubar o foco.** Cabeça clara num corpo escuro vira o ponto focal errado; manter perto do valor do
  corpo e marcar com olhos/acento.
- **Cor de identidade domina.** Lava larga demais transforma rocha preta em unidade verde; fina demais some. Faixa
  regular lê como robô listrado: costura irregular, poucas e largas.
- Arma longa e fina vira linha de 1 px: engrossar (dois tons ajudam). Baioneta pontuda lê lâmina, bloco lê porrete.
- Cor de time (azul e vermelho vivos) fora do corpo: gola azul colide com o disco do time.
- Corpo escuro some em chão escuro: um tom de topo mais claro.

### Armadilhas do pipeline
- **A pega é medida da geometria no antebraço** (`anim_refresh.grips`): mudar um espigão ou a arma ali muda a entrada
  da animação sem aviso. Conferir a linha `HAND_UNIT` (grip, `other_hand_miss`, `strike_arc`, ações) contra a do original.
- Uma peça = um tom e um osso. Correia que abraça o corpo precisa de função de superfície ou de interseção com o
  corpo crescido.
- Sem viewport: folga entre peças que se movem (torre × motor, para-lama × pneu) só aparece no build; olhar `clips.png`.
- Mínimo de 3 rodadas construir-olhar-corrigir por unidade; ombro, arma e rosto costumam pedir 3 ou 4.

### Processo
- Brief único por unidade, agente novo, script próprio; o original só sai depois da revisão cega.
- Revisão cega: imagens apenas, rótulos embaralhados, critérios genéricos, tamanho real primeiro.
- Comparar ferramentas só com braço de controle (mesmo brief, agente novo em cada uma). Sem isso mede-se esforço, não
  ferramenta: o piloto 1 (sem controle) dava vantagem ao Forma, o piloto 2 inverteu.

## Limites do Forma anotados (se alguém voltar a ele)
Sem rig, UV, pele ou animação. Sem "apontar para" (trigonometria na mão), sem variável local nem condicional, `loft`
com mínimo de 8 segmentos, `sphere` e `deform` geram milhares de faces, `bevel` falha em perfil côncavo, uma peça não
leva dois tons. Avaliação em 10-15 ms não reduziu tokens nem tempo: o gargalo é olhar e corrigir.
