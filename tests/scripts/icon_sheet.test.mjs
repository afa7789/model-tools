// Modo folha dos ícones (tools/icon_art/sheet.mjs): só as partes puras, sem rede e sem ImageMagick.
import assert from 'node:assert/strict';
import test from 'node:test';
import { buildSheetPrompt, cropBox, detectGrid, gutterCorners, kindOf, layoutSheets, pickGroups, promptHash, sheetGroups, sheetManifest, simplifySubject } from '../../tools/icon_art/sheet.mjs';
import { assignDominant, candidates, cellInks, hueBucket, hueShare, nameColours } from '../../tools/icon_art/dominant.mjs';

const GREY = [128, 128, 128];
const DARK = [18, 17, 16];

// Folha sintética: fundo cinza, células escuras nas faixas dadas (calhas desiguais de propósito), um miolo creme em cada.
function synth(W, H, xs, ys) {
  const rgb = new Uint8Array(W * H * 3);
  const put = (x, y, c) => rgb.set(c, 3 * (y * W + x));
  for (let y = 0; y < H; y += 1) for (let x = 0; x < W; x += 1) put(x, y, GREY);
  for (const [y0, y1] of ys) for (const [x0, x1] of xs) {
    for (let y = y0; y < y1; y += 1) for (let x = x0; x < x1; x += 1) put(x, y, DARK);
    for (let y = y0 + 12; y < y1 - 12; y += 1) for (let x = x0 + 12; x < x1 - 12; x += 1) put(x, y, [232, 215, 174]);
  }
  return rgb;
}

test('layoutSheets: grupo pequeno encolhe a grade; grade nunca mais alta que larga; grupo grande repartido por igual', () => {
  assert.deepEqual(layoutSheets(13), [{ cols: 4, rows: 4, count: 13, aspect: '1:1' }]);
  assert.deepEqual(layoutSheets(27).map((l) => [l.cols, l.rows, l.count, l.aspect]), [[4, 4, 14, '1:1'], [4, 4, 13, '1:1']]);
  assert.deepEqual(layoutSheets(25), [{ cols: 5, rows: 5, count: 25, aspect: '1:1' }]);
  for (let n = 1; n <= 80; n += 1) for (const l of layoutSheets(n)) assert.ok(l.rows <= l.cols && l.cols * l.rows >= l.count, `n=${n}`);
  assert.equal(layoutSheets(12)[0].aspect, '3:2');
});

test('buildSheetPrompt: estilo uma vez, grade estrita, moldura da raça e um array JSON com a cor de cada célula', () => {
  const cells = [{ id: 'unit.a', subject: 'bust of a zombie: a bald head, a tied mouth, a torn tunic, a tin can', colour: ['#6FE06A', 'green'] }, { id: 'unit.b', subject: 'a "quoted" pod', colour: ['#9957E3', 'violet'] }, { id: 'unit.c', subject: 'a wolf', colour: ['#FF2A2A', 'red'] }];
  const sheet = { cols: 2, rows: 2, kind: 'unit', frame: ['#0B8055', 'Undead faction ink'], cells };
  const p = buildSheetPrompt(sheet);
  assert.match(p, /exactly 2 columns by 2 rows = 4 square cells/);
  assert.equal(p.split('Silkscreen / stencil print game icons').length, 2);
  assert.match(p, /FRAME ink of this sheet: #0B8055 \(Undead faction ink\)/);
  const json = JSON.parse(p.slice(p.indexOf('[\n'), p.indexOf('\n]') + 2));
  assert.deepEqual(json.map((c) => [c.cell, c.row, c.col, c.colour, c.subject]), [
    [1, 1, 1, '#6FE06A (green)', 'bust of a zombie: a bald head, a tied mouth'], [2, 1, 2, '#9957E3 (violet)', 'a "quoted" pod'], [3, 2, 1, '#FF2A2A (red)', 'a wolf']]);
  assert.match(p, /last 1 cell\(s\) stay empty/);
  assert.equal(promptHash(p), promptHash(buildSheetPrompt(sheet)));
  assert.throws(() => buildSheetPrompt({ ...sheet, cols: 1 }), /não comporta/);
});

test('simplifySubject: unidade fica com quem é + 2 feições; o resto com a primeira ideia, sem conectivo solto no fim', () => {
  assert.equal(simplifySubject('a wolf', 'generic'), 'a wolf');
  assert.equal(simplifySubject('a horned vampire lord head with an open fanged mouth drinking one thick stream poured from a heart held high', 'generic'), 'a horned vampire lord head with an open fanged mouth drinking one thick stream poured');
  assert.equal(simplifySubject('a butcher shed with an overhead hook rail running out of the facade, a torn awning, a low brick chimney and a vat', 'building'), 'a butcher shed with an overhead hook rail running out of the facade, a torn awning');
});

test('dominant: faixas de matiz, espalhamento com teto por folha e tintas da célula', () => {
  assert.deepEqual(['#E0243C', '#FF6A1F', '#9BE02E', '#5CC8F5', '#A070F0', '#8C8C8C'].map(hueBucket), ['red', 'orange', 'green', 'blue', 'violet', 'neutral']);
  const green = ['#6FE06A']; // dez células que só sabem ser verdes: o teto de 40% manda as outras para o rodízio de materiais
  const out = assignDominant(Array.from({ length: 10 }, () => green));
  assert.equal(out.filter((h) => hueBucket(h) === 'green').length, 4);
  assert.ok(hueShare(out).share <= 0.4);
  assert.deepEqual(assignDominant([['#FF2A2A', '#6FE06A']]), ['#FF2A2A']);
  assert.deepEqual(assignDominant([[]]).length, 1);
  // cor do efeito (pinned) ganha do teto: escolhe antes das outras, usa o tom vizinho e, sem tom livre, fica na cor do efeito
  const frost = ['#5CC8F5', '#7FE8E0']; const any = ['#5CC8F5', '#FF6A1F'];
  const pin = assignDominant([any, any, frost, frost, frost], 0.4, [false, false, true, true, true]);
  assert.deepEqual(pin.map(hueBucket), ['orange', 'orange', 'blue', 'blue', 'teal']);
  assert.equal(assignDominant([['#9BE02E'], ['#9BE02E'], ['#9BE02E']], 0.4, [true, true, true]).filter((h) => h === '#9BE02E').length, 3);
  const inks = cellInks('#6FE06A', '#0B8055');
  assert.deepEqual(inks.map((i) => i[1]), ['dominant', 'shade', 'frame']);
  assert.equal(inks[0][0], '#6FE06A');
  assert.notEqual(inks[1][0], inks[0][0]);
  const ctx = { unitAccents: new Map([['n00B', ['#6FE06A']], ['u005', ['#2FD47C']]]), accentOf: (id) => (id === 'skill.immolation' ? '#FF6A1F' : null), buildingAbility: new Map(), ownerKey: (n) => (n === 'Zombie' ? 'n00B' : undefined) };
  // Rot é ImmolationPerSecond (família fogo), mas no jogo é miasma: a regra do NOME ganha da família
  assert.equal(candidates({ id: 'skill.A01L', cat: 'skill', ability: 'A01L', name: 'Rot', family: 'skill.immolation', owners: ['Zombie'] }, ctx)[0], '#9BE02E');
  assert.deepEqual(candidates({ id: 'skill.A012', cat: 'skill', ability: 'A012', name: 'Burn', family: 'skill.immolation', owners: ['Zombie'] }, ctx), ['#FF6A1F', '#6FE06A']);
  assert.deepEqual(nameColours({ ability: 'A01T', name: 'Decay' }).map(hueBucket), ['green', 'yellow']);
  assert.deepEqual(nameColours({ ability: 'A0ZZ', name: 'Burn' }), []);
  assert.deepEqual(candidates({ id: 'unit.n00B', cat: 'unit' }, ctx), ['#6FE06A']);
  assert.deepEqual(candidates({ id: 'building.h01R', cat: 'building', name: 'Cart', unit: 'u005' }, ctx), ['#2FD47C']);
});

test('detectGrid: acha as células pelas calhas, mesmo desiguais; sem calha cai na grade nominal', () => {
  const xs = [[10, 100], [118, 205], [220, 310]];
  const ys = [[14, 96], [120, 204]];
  const g = detectGrid(synth(320, 220, xs, ys), 320, 220, 3, 2);
  assert.deepEqual(g.detected, { x: true, y: true });
  assert.deepEqual(g.bg, GREY);
  assert.deepEqual(g.cells.map((c) => [c.x, c.y, c.w, c.h]), ys.flatMap(([y0, y1]) => xs.map(([x0, x1]) => [x0, y0, x1 - x0, y1 - y0])));
  const flat = detectGrid(new Uint8Array(300 * 200 * 3).fill(18), 300, 200, 3, 2); // folha sem calhas
  assert.deepEqual(flat.detected, { x: false, y: false });
  assert.deepEqual(flat.cells[4], { x: 100, y: 100, w: 100, h: 100 });
});

test('cropBox + gutterCorners: quadrado centrado com recuo; canto que ainda é fundo da folha é apontado', () => {
  assert.deepEqual(cropBox({ x: 10, y: 20, w: 100, h: 80 }), { x: 24, y: 24, s: 72 });
  const rgb = synth(120, 120, [[10, 110]], [[10, 110]]);
  for (const [x, y] of [[10, 10], [11, 10], [10, 11]]) rgb.set(GREY, 3 * (y * 120 + x)); // canto arredondado em cima à esquerda
  assert.deepEqual(gutterCorners(rgb, 120, { x: 10, y: 10, s: 100 }, GREY), [0]);
});

test('sheetManifest: célula → id, hash do prompt e custo real rateado', () => {
  const cells = [{ id: 'unit.a', subject: 'x' }, { id: 'unit.b', subject: 'y', gate: { thin64: 0.2, pass: true } }];
  const grid = { detected: { x: true, y: false }, cells: [{ x: 0, y: 0, w: 100, h: 100 }, { x: 100, y: 0, w: 100, h: 100 }] };
  const m = sheetManifest({ sheet: 'undead-1-abc', group: 'undead', model: 'm', quality: 'low', cols: 2, rows: 1, aspect: '3:2', prompt: 'P', cost: 0.0097, grid, cells });
  assert.equal(m.prompt_hash, promptHash('P'));
  assert.equal(m.cost_per_icon_usd, 0.00485);
  assert.deepEqual(m.cells.map((c) => [c.cell, c.row, c.col, c.id]), [[1, 1, 1, 'unit.a'], [2, 1, 2, 'unit.b']]);
  assert.deepEqual(m.cells[1].box, { x: 105, y: 5, s: 90 });
  assert.deepEqual(m.cells[1].gate, { thin64: 0.2, pass: true });
  assert.notEqual(m.cells[0].subject_hash, m.cells[1].subject_hash);
});

test('sheetGroups: tudo da raça nas folhas da raça (um tipo por folha), skill de várias raças e figuras sem raça à parte, arte fixa fora', () => {
  const specs = [
    { id: 'unit.n00B', cat: 'unit', race: 'Undead', key: 'undead' },
    { id: 'builder.undead', cat: 'builder', race: 'Undead', key: 'undead' },
    { id: 'building.h01Q', cat: 'building', race: 'Undead', key: 'undead' },
    { id: 'skill.A01L', cat: 'skill', ability: 'A01L', race: 'Undead', key: 'undead' },
    { id: 'skill.A070', cat: 'skill', ability: 'A070', race: null },
    { id: 'race.undead', cat: 'race', race: 'Undead', key: 'undead', fixed: 'x.png' },
    { id: 'summon.u004', cat: 'summon', race: null },
    { id: 'builder.ultimate', cat: 'builder', race: null },
    { id: 'skill.immolation', cat: 'skill', race: null },
    { id: 'command.move', cat: 'command', race: null },
    { id: 'unit.e006', cat: 'unit', race: 'Nature', key: 'nature' },
    { id: 'skill.root', cat: 'skill', race: null },
  ];
  const g = sheetGroups(specs, new Map([['skill.immolation', 'fire'], ['skill.root', 'nature']]));
  assert.deepEqual(Object.fromEntries([...g].map(([k, v]) => [k, v.map((s) => s.id)])), {
    'undead-units': ['unit.n00B', 'builder.undead'], 'undead-buildings': ['building.h01Q'], 'undead-skills': ['skill.A01L'], 'skills-shared': ['skill.A070'],
    summon: ['summon.u004', 'builder.ultimate'], 'fx-fire': ['skill.immolation'], 'fx-physical': ['command.move'],
    'nature-units': ['unit.e006'], 'fx-nature': ['skill.root'], // raça `nature` e acento `nature` nunca na mesma folha
  });
  for (const list of g.values()) assert.equal(new Set(list.map((s) => !!s.race)).size, 1);
  assert.deepEqual(pickGroups(g, 'undead'), ['undead-units', 'undead-buildings', 'undead-skills']);
  assert.deepEqual(pickGroups(g, 'fx-fire,nature'), ['fx-fire', 'nature-units']);
  assert.equal(pickGroups(g, 'all').length, g.size);
  assert.throws(() => pickGroups(g, 'nope'), /grupo desconhecido/);
  assert.deepEqual(['undead-units', 'undead-buildings', 'undead-skills', 'summon', 'fx-fire'].map(kindOf), ['unit', 'building', 'generic', 'unit', 'generic']);
});

test('emblema: folhas quadradas sem órfãos, grade nominal e prompt sem moldura com acento por célula', async () => {
  const { autoEmblemSubject, bodyInks, buildEmblemPrompt, emblemSheets, gridCells, readEmblemSubjects, snapBoundaries } = await import('../../tools/icon_art/emblem.mjs');
  assert.deepEqual(emblemSheets(Array.from({ length: 27 }, (_, i) => i)).map((x) => x.length), [16, 11]);
  assert.deepEqual(emblemSheets(Array.from({ length: 18 }, (_, i) => i)).map((x) => x.length), [9, 9]);
  const hits = new Array(400).fill(0); hits[110] = 9; hits[200] = 5; hits[290] = 9; // divisa 1 escorrega para 110; a 2 fica; a 3 vai a 290
  assert.deepEqual(snapBoundaries(hits, 4), [0, 110, 200, 290, 400]);
  assert.deepEqual(gridCells([0, 110, 200, 290, 400], [0, 100, 200, 300, 400], 6).at(-1), { x: 110, y: 100, w: 90, h: 100 });
  assert.equal(autoEmblemSubject('bust of a gaunt zombie: a bald head, a gag, a tunic', 'unit'), 'a gaunt zombie: a bald head, a gag');
  assert.equal(autoEmblemSubject('a lizard fang dripping three fat venom drops onto a small figure walking slowly', 'generic'), 'a lizard fang dripping three fat venom drops');
  assert.equal(autoEmblemSubject('a small figure', 'generic'), 'a small figure');
  assert.deepEqual(bodyInks([['#55665B', 'x'], ['#454A50', 'y'], ['#3D67FE', 'z']]).map((i) => i[0]).slice(0, 3), ['#55665B', '#454A50', '#D8D0BC']);
  const p = buildEmblemPrompt({ n: 4, cells: [{ subject: 'an anchor', accent: ['#3CF0F0', 'cyan'] }], refs: 4, kind: 'building' });
  assert.match(p, /BUILDINGS of one faction/);
  assert.match(p, /NO cell frames/);
  assert.match(p, /"accent": "#3CF0F0 \(cyan\)"/);
  assert.match(p, /last 15 grid square/);
  // manchas: 3 emblemas largos que não respeitam a grade de 4 colunas saem inteiros e em ordem de leitura; nº errado = null
  const { blobBoxes } = await import('../../tools/icon_art/emblem.mjs');
  const mask = new Uint8Array(400 * 400);
  const paint = (x0, y0, x1, y1) => { for (let y = y0; y < y1; y += 1) for (let x = x0; x < x1; x += 1) mask[y * 400 + x] = 1; };
  paint(280, 20, 380, 120); paint(10, 30, 120, 110); paint(150, 10, 250, 100); paint(150, 104, 170, 116); // a 4ª é peça solta do 2º
  assert.deepEqual(blobBoxes(mask, 400, 400, 3).map((b) => [b.x, b.x + b.w]), [[0, 128], [136, 264], [272, 392]]);
  assert.equal(blobBoxes(mask, 400, 400, 4), null);
  // migalha do vizinho: a ponta de 6x8 que entra pela borda direita da caixa sai; o emblema (mesmo encostado em cima) fica
  const { borderCrumbs } = await import('../../tools/icon_art/emblem.mjs');
  const box = { x: 0, y: 30, w: 130, h: 90 };
  paint(124, 60, 130, 68);
  assert.equal(borderCrumbs(mask, 400, box).length, 6 * 8);
  const subjects = readEmblemSubjects();
  for (const [id, s] of subjects) assert.ok(/^#[0-9A-F]{6}$/.test(s.accent[0]) && s.subject.includes('is the accent') || s.subject.includes('are the accent'), id);
});
