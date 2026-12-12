// Registro congelado das 14 raças: nome, arquétipo, OBJETO escolhido para o emblema e os 3 TONS.
// Fonte da lore: reports/design/00-world-brief.md + reports/design/race-<key>.md (quando existe).
// NÃO editar durante a produção dos ícones: os módulos em `races/<key>.mjs` dependem desta lista.

export const STYLE = {
  paper: '#E8D7AE', // tinta clara de knockout (detalhes vazados)
  ink: '#171717',
  bg: '#121110', // fundo do ícone: near-black
  canvas: 1024,
};

// Prompt de estilo compartilhado pelas 14 raças (o "1 prompt" da família de ícones).
// Ambientação: dieselpunk dark-fantasy "Século do Óleo" (reports/design/00-art-bible.md).
export const STYLE_HEAD = 'Dieselpunk dark-fantasy game icon: a single bold emblem centred on a solid dark background, like a worn stencil insignia painted on the iron hull of a war machine.';
export const STYLE_TAIL = 'The emblem alone fills the square image almost edge to edge on a near-black background (#121110) — nothing else in the picture, only a hair-thin margin. Flat limited palette of {TONES} plus cream highlights and thick hand-painted black outlines; earth and iron dominate, one saturated accent only. Bold broad shapes and very few large details — minimal detail, everything still readable at 64px; dark machine parts sit in warm leather and brass tones with cream keylines so they never merge into the dark background. Matte, sooty, oil-stained finish: chipped stencil edges, uneven paint density, rust and wear on the artwork itself. No text, no letters, no numbers, no caption, no border, no frame, no paper background. No gradients, no photorealism, no glossy finish, no neon, no 3D render.';
export const STYLE_NEGATIVE = 'text, letters, numbers, caption, watermark, border, frame, paper background, white background, vintage poster, retro mid-century print, tiny details, thin delicate lines, busy composition, photorealism, perfect digital finish, neon colours, smooth gradients, glow, 3D render, overly clean vector lines, plastic texture, excessive detail, glossy surface, high saturation.';

export const RACES = [
  {
    key: 'chaos',
    name: 'Chaos',
    archetype: 'A Indústria do Terror',
    doc: 'reports/design/race-chaos.md',
    subject: 'válvula industrial aberta como ferida, com cruz invertida ao centro',
    subjectEn: 'an industrial pressure valve split open like a wound, an inverted cross at its centre',
    construction: 'A circular valve body with four bolt flanges, split by a vertical wound-shaped gap; a heavy inverted cross stands inside the gap and a thin ember glow leaks from the seam.',
    tones: [
      {name: 'Preto-Fuligem', hex: '#15110F'},
      {name: 'Ferro-Tartáreo', hex: '#4A4444'},
      {name: 'Sangue-Vivo', hex: '#D6001C'},
    ],
  },
  {
    key: 'corrupted',
    name: 'Corrupted',
    archetype: 'A Floresta Fantasma',
    doc: 'reports/design/race-corrupted.md',
    subject: 'cogumelo pútrido com um olho de resina no meio do chapéu',
    subjectEn: 'a rotting mushroom whose cap carries a single amber resin eye',
    construction: 'A wide irregular cap over a short gnarled stem, gill lines under the cap, one amber eye set in the middle of the cap and black sap dripping from the rim.',
    tones: [
      {name: 'Casca Pútrida', hex: '#4A4B2E'},
      {name: 'Seiva Negra', hex: '#17130F'},
      {name: 'Verde-Necromante', hex: '#39FF14'},
    ],
  },
  {
    key: 'desert',
    name: 'Desert',
    archetype: 'O Poço a Céu Aberto',
    doc: 'reports/design/race-desert.md',
    subject: 'torre de perfuração de madeira com flare aceso no topo',
    subjectEn: 'a timber drilling derrick with a lit gas flare at its crown',
    construction: 'A four-legged wooden A-frame derrick with cross-bracing, topped by a small platform where an orange flare burns; oil drums and a pipe elbow sit at the base.',
    tones: [
      {name: 'Areia Cozida', hex: '#C2B280'},
      {name: 'Tamareira Morta', hex: '#6F5C42'},
      {name: 'Chama de Poço', hex: '#FF9218'},
    ],
  },
  {
    key: 'elemental',
    name: 'Elemental',
    archetype: 'Os Primitivos do Subsolo',
    doc: 'reports/design/00-world-brief.md',
    subject: 'quatro massas primordiais: rocha, vento, fogo e elétrico',
    subjectEn: 'four primal masses: rock, wind, fire and lightning',
    construction: 'A jagged brown rock mass anchors the base, a broad silver wind band curls around it, a bright yellow flame rises from the rock crown and a cyan lightning bolt strikes down into the stone.',
    tones: [
      {name: 'Rocha Argilosa', hex: '#5C4033'},
      {name: 'Vento Prateado', hex: '#D3D3D3'},
      {name: 'Arco Elétrico', hex: '#00FFFF'},
      {name: 'Fogo Dourado', hex: '#FFD700'},
    ],
  },
  {
    key: 'elf',
    name: 'Elf',
    archetype: 'A Academia Nobre',
    doc: 'reports/design/race-elf.md',
    subject: 'livro pesado com fecho de metal nobre e brasão',
    subjectEn: 'a heavy tome with a noble metal clasp and crest',
    construction: 'A thick closed book seen front-on: a brass-bound cover with a dark leather spine and a broad strap, a large blue enamel medallion bearing a crown at the centre, a cream page block showing at the right edge, and brass corner fittings.',
    tones: [
      {name: 'Latão de Oficina', hex: '#8A6B32'},
      {name: 'Tinta de Planta', hex: '#124545'},
      {name: 'Azul de Academia', hex: '#1FA8E8'},
    ],
  },
  {
    key: 'human',
    name: 'Human',
    archetype: 'O Estado-Maior Industrial',
    doc: 'reports/design/race-human.md',
    subject: 'pavês de aço com cruz stencil vazada',
    subjectEn: 'a tall steel pavise shield bearing a stencil cross',
    construction: 'A tall heater-shaped shield seen front-on with a riveted border and a broad stencil cross knocked out of the plate; a short trench club crosses behind the shield.',
    tones: [
      {name: 'Oliva Estado-Maior', hex: '#4D5D53'},
      {name: 'Aço de Fuzil', hex: '#454A50'},
      {name: 'Azul de Insígnia', hex: '#2E52E8'},
    ],
  },
  {
    key: 'mech',
    name: 'Mech',
    archetype: 'A Aristocracia do Poço',
    doc: 'reports/design/race-mech.md',
    subject: 'engrenagem pesada atravessada por uma broca de perfuração',
    subjectEn: 'a heavy gear crossed by a drilling bit',
    construction: 'A thick toothed gear ring studded with rivets, a conical drill bit passing through its centre at an angle, and a small sooted chimney at the upper right.',
    tones: [
      {name: 'Ferro de Caldeira', hex: '#42484D'},
      {name: 'Latão de Poço', hex: '#8C6B33'},
      {name: 'Chama-Piloto', hex: '#FFE600'},
    ],
  },
  {
    key: 'naga',
    name: 'Naga',
    archetype: 'A Frente Abissal',
    doc: 'reports/design/race-naga.md',
    subject: 'âncora de almirantado fundida a uma válvula, gotejando luz verde',
    subjectEn: 'an admiralty anchor fused with a pipe valve, dripping green light',
    construction: 'A rusted admiralty anchor with a ring at the top of the shank, a pipe valve welded across the crown, small coral growth and a drip of glowing green at the fluke.',
    tones: [
      {name: 'Breu Abissal', hex: '#131210'},
      {name: 'Bronze Verdigris', hex: '#4E8C86'},
      {name: 'Turquesa de Válvula', hex: '#1CC8B4'},
    ],
  },
  {
    key: 'nature',
    name: 'Nature',
    archetype: 'A Floresta que Metaboliza',
    doc: 'reports/design/race-nature.md',
    subject: 'tronco vivo sangrado por um espigão, com cogumelo-lampião',
    subjectEn: 'a living tree trunk tapped by a spigot, with a glowing mushroom lamp',
    construction: 'A thick upright trunk section with two sawn branches, a metal spigot driven into the bark dripping bright sap into a small bucket, and a luminous mushroom growing from the base.',
    tones: [
      {name: 'Casca Viva', hex: '#4A3B2C'},
      {name: 'Musgo Verdolengo', hex: '#5C6B3E'},
      {name: 'Seiva Clara', hex: '#8ECC2D'},
    ],
  },
  {
    key: 'nightelf',
    name: 'Nightelf',
    archetype: 'As Lunáticas de Véspera',
    doc: 'reports/design/race-nightelf.md',
    subject: 'glaive atravessando o crescente lunar',
    subjectEn: 'a glaive blade crossing a crescent moon',
    construction: 'A slender blade-thin crescent moon with a long curved glaive passing through it diagonally; a few stars and a low mist band at the bottom.',
    tones: [
      {name: 'Véspera', hex: '#3B3550'},
      {name: 'Prata Oxidada', hex: '#8B939B'},
      {name: 'Ametista de Véspera', hex: '#B14DE6'},
    ],
  },
  {
    key: 'northern',
    name: 'Northern',
    archetype: 'O Óleo Congelado',
    doc: 'reports/design/race-northern.md',
    subject: 'lampião de nevasca coberto de gelo',
    subjectEn: 'a snowstorm lantern crusted with ice',
    construction: 'A boxy railway lantern with a wire guard and a top handle, an amber flame inside the glass, ice shards growing from the base and one side, and a black oil stain beneath it.',
    tones: [
      {name: 'Ferro Azulado', hex: '#39434E'},
      {name: 'Gelo Crivo', hex: '#A6DCF2'},
      {name: 'Âmbar de Nevasca', hex: '#FFB224'},
    ],
  },
  {
    key: 'orc',
    name: 'Orc',
    archetype: 'Os Queimadores de Poço',
    doc: 'reports/design/race-orc.md',
    subject: 'machado de guerra tribal em chamas cruzado com uma marreta industrial',
    subjectEn: 'a flaming tribal war axe crossed with an industrial sledge hammer',
    construction: 'Two heavy weapons crossed in an X: a large tribal war axe with a slim haft rising diagonally, its broad rusted blade edged in flame, crossed by an industrial sledge hammer with a blocky rectangular head and machined faces; big flame tongues crown the blade and the hammer head.',
    tones: [
      {name: 'Fuligem', hex: '#1A1716'},
      {name: 'Ferrugem Tribal', hex: '#7E3420'},
      {name: 'Brasa Tribal', hex: '#FF5E12'},
    ],
  },
  {
    key: 'pandaren',
    name: 'Pandaren Empire',
    archetype: 'A Neutralidade Armada',
    doc: 'reports/design/00-world-brief.md',
    subject: 'barril de comércio com duas espadas cruzadas atrás',
    subjectEn: 'a trade barrel with two crossed swords behind it',
    construction: 'A stout trade barrel seen front-on; two swords cross behind it, their bright blades reaching to the upper corners and brass hilts showing at the lower sides; a brass coin on the barrel face.',
    tones: [
      {name: 'Laca Imperial', hex: '#E84D8E'},
      {name: 'Jade de Comércio', hex: '#00A86B'},
      {name: 'Terracota de Chá', hex: '#C64E3D'},
    ],
  },
  {
    key: 'undead',
    name: 'Undead',
    archetype: 'A Fábrica de Carne',
    doc: 'reports/design/race-undead.md',
    subject: 'crânio com respirador improvisado',
    subjectEn: 'a skull wearing an improvised gas respirator',
    construction: 'A frontal skull with a riveted leather respirator strapped over the jaw, a black resin-filled crack across the cranium, and a glass vial of green ectoplasm hanging at the side.',
    tones: [
      {name: 'Osso Cru', hex: '#D8D0BC'},
      {name: 'Couro de Máscara', hex: '#6E4A34'},
      {name: 'Ecto-Verde', hex: '#0B8055'},
    ],
  },
];

export const DEMOS = [
  {
    key: '_example',
    name: 'Reference',
    archetype: 'Demonstração dos primitivos',
    doc: 'scripts/race_icons/races/_example.mjs',
    subject: 'exemplo de referência (bússola sobre engrenagem)',
    subjectEn: 'reference sample (compass rose over a gear)',
    construction: 'Shows every drawing primitive of the engine so the 14 race modules can copy the house style.',
    tones: [
      {name: 'Ink Navy', hex: '#123F72'},
      {name: 'Petrol Teal', hex: '#3F7C83'},
      {name: 'Burnt Red', hex: '#D93628'},
    ],
  },
];

export const byKey = (key) => [...RACES, ...DEMOS].find((r) => r.key === key);

export const toneLine = (race) => race.tones.map((t) => `${t.hex} (${t.name})`).join(', ');

export function promptFor(race) {
  return [
    STYLE_HEAD,
    `${race.subjectEn}.`,
    race.construction,
    STYLE_TAIL.replace('{TONES}', toneLine(race)),
  ].join(' ');
}
