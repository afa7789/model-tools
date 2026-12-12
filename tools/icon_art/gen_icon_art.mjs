// Gerador de ícones por IA (gateway ppq, modelo nano-banana-2-1) com o prompt v2: gramática do motor de ícones de raça
// (tools/icon_art/prompt_v2.mjs), sujeito por id vindo do lore (assets/icons/subjects.tsv) e 3 imagens de referência
// de estilo por chamada. Cada ícone gerado passa pelo pós-processo determinístico (postprocess.mjs).
// Resume-safe (pula o id que já tem <out>/raw/<id>.png), concorrência limitada, retries limitados, PARA em erro de
// crédito/autenticação. A chave NUNCA é impressa nem gravada.
//
// Chave: $PPQ_API_KEY, senão provider.ppq.options.apiKey em ~/.config/opencode/opencode.json.
//
// Uso:
//   node tools/icon_art/gen_icon_art.mjs prompts                      # escreve os prompts v2 em assets/icons/prompts (sem rede)
//   node tools/icon_art/gen_icon_art.mjs v2 --out artifacts/icons-v2/full [--ids a,b] [--concurrency 4] [--max-cost USD]
//        [--force] [--noref] [--dry-run] [--accent]   # --accent: tinta de acento da família (generic_accents.tsv); # grava <out>/raw/<id>.png (512 px, IA), <out>/post/<id>.png (pós) e <out>/prompts
//   node tools/icon_art/gen_icon_art.mjs sheet --group <raça|raça-units|raça-buildings|raça-skills|fx-família|summon|all> [--ids a,b] [--cols 5 --rows 6] [--out dir] [--dry-run]
//        [--max-cost USD] [--resolution 2K] [--ref] [--force] [--crop-only] [--bold]   # UMA chamada por folha (tools/icon_art/sheet.mjs); modelo e
//        # qualidade de $CF_IMAGE_MODEL / $CF_IMAGE_QUALITY (padrão gpt-image-2.5-sunburst, low). Grava <out>/sheets/<folha>.png
//        # + .json (manifesto), <out>/raw/<id>.png (célula recortada) e <out>/post/<id>.png. Folha que já existe NÃO é pedida
//        # de novo: só recorta (dá para pôr ali uma folha feita fora do gateway com o prompt de <out>/prompts/<folha>.txt).
//   node tools/icon_art/gen_icon_art.mjs install --from artifacts/icons-v2/full   # <from>/post -> assets/icons/png (128 px) + generated.tsv
// Gates de qualidade: node tools/icon_art/gates.mjs (ver gates.mjs).
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { postprocess, STROKE_BOLD, STROKE_V2 } from './postprocess.mjs';
import { gate } from './gates.mjs';
import { assignDominant, candidates, cellInks, hueBucket, hueShare, MAX_SHARE, nameColours, readUnitAccents } from './dominant.mjs';
import { buildSheetPrompt, CELL_BG, cropBox, detectGrid, gutterCorners, kindOf, layoutSheets, pickGroups, promptHash, sheetGroups, sheetManifest } from './sheet.mjs';
import { autoEmblemSubject, blobBoxes, bodyInks, borderCrumbs, buildEmblemPrompt, EMBLEM_BG, emblemSheets, gridCells, readEmblemSubjects, snapBoundaries } from './emblem.mjs';
import { fromGame } from '../game_root.mjs';
const { applyV2, effectiveSubject, iconInks, NEGATIVE_V2, readFamilies, readSubjects, refKeys, refPath, applyAccents } = await fromGame('tools/icon_art/prompt_v2.mjs');
const { hexToRgb } = await fromGame('tools/icon_art/oklab.mjs');
const { readAccents } = await fromGame('tools/icon_art/accents.mjs');
const { abilitySpecs, allSpecs, readState, relOf, root, sha, stateFile } = await fromGame('tools/icon_art/specs.mjs');
const { boxCut } = await fromGame('tools/icon_art/cut_check.mjs');

const ENDPOINT = 'https://api.ppq.ai/v1/images/generations';
const MODEL = 'nano-banana-2-1';
const COST_PER_CALL = 0.0023; // 1K no gateway ppq (cost do payload), gravado em generated.tsv
const iconsDir = path.join(root, 'assets', 'icons');
const args = process.argv.slice(2);
const cmd = args[0];
const opt = (name, dflt) => { const i = args.indexOf(`--${name}`); return i < 0 ? dflt : (args[i + 1] ?? true); };
const flag = (name) => args.includes(`--${name}`);

function writeState(m) {
  const rows = [...m.entries()].sort(([a], [b]) => (a < b ? -1 : 1)).map(([id, v]) => [id, v.promptHash, v.pngSha, v.cost, v.model ?? ''].join('\t'));
  fs.mkdirSync(iconsDir, { recursive: true });
  fs.writeFileSync(stateFile, `id\tprompt_hash\tpng_sha256\tcost_usd\tmodel\n${rows.join('\n')}\n`);
}

function apiKey() {
  if (process.env.PPQ_API_KEY) return process.env.PPQ_API_KEY;
  const cfg = path.join(os.homedir(), '.config', 'opencode', 'opencode.json');
  if (fs.existsSync(cfg)) return JSON.parse(fs.readFileSync(cfg, 'utf8')).provider.ppq.options.apiKey;
  throw new Error('sem PPQ_API_KEY no ambiente e sem opencode.json');
}

function writePrompts(specs) {
  for (const s of specs.filter((x) => !x.fixed)) {
    const f = path.join(iconsDir, relOf(s, 'txt', 'prompts'));
    fs.mkdirSync(path.dirname(f), { recursive: true });
    if (!fs.existsSync(f) || fs.readFileSync(f, 'utf8') !== s.prompt) fs.writeFileSync(f, s.prompt);
  }
}

class Fatal extends Error {}
const CREDIT_RE = /credit|balance|insufficient|quota|payment|billing|funds/i;

async function callApi(prompt, key, extra = {}) {
  const body = JSON.stringify({ model: MODEL, prompt, aspect_ratio: '1:1', resolution: '2K', n: 1, ...extra });
  const res = await fetch(ENDPOINT, { method: 'POST', body, headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, signal: AbortSignal.timeout(300000) });
  const text = await res.text();
  if (res.status === 401 || res.status === 402 || res.status === 403 || (!res.ok && CREDIT_RE.test(text))) throw new Fatal(`HTTP ${res.status}: ${text.slice(0, 200)}`);
  if (!res.ok) { const e = new Error(`HTTP ${res.status}: ${text.slice(0, 200)}`); e.retry = res.status === 429 || res.status >= 500; throw e; }
  const r = JSON.parse(text);
  const item = r.data?.[0];
  const img = item?.b64_json ? Buffer.from(item.b64_json, 'base64') : Buffer.from(await (await fetch(item.url, { signal: AbortSignal.timeout(120000) })).arrayBuffer());
  return { img, cost: Number(r.cost ?? 0) };
}

async function withRetries(fn) {
  const waits = [4000, 12000];
  for (let i = 0; ; i += 1) {
    try { return await fn(); } catch (e) {
      const transient = !(e instanceof Fatal) && (e.retry !== false);
      if (!transient || i >= waits.length) throw e;
      await new Promise((r) => setTimeout(r, waits[i]));
    }
  }
}

async function generateV2(specs) {
  const out = path.resolve(String(opt('out', path.join(root, 'artifacts', 'icons-v2', 'full'))));
  const subjects = readSubjects();
  const ids = new Set(String(opt('ids', [...subjects.keys()].join(','))).split(','));
  if (flag('accent')) specs = applyAccents(specs);
  const todo = specs.filter((s) => !s.fixed && ids.has(s.id) && (flag('force') || !fs.existsSync(path.join(out, 'raw', `${s.id}.png`))));
  console.log(`v2: ${todo.length} ícone(s) -> ${out}${flag('dry-run') ? ' (dry-run)' : ''}`);
  for (const d of ['raw', 'post', 'prompts']) fs.mkdirSync(path.join(out, d), { recursive: true });
  const key = flag('dry-run') ? null : apiKey();
  const maxCost = Number(opt('max-cost', Infinity));
  const refCache = new Map();
  const dataUri = (k) => { if (!refCache.has(k)) refCache.set(k, `data:image/png;base64,${fs.readFileSync(refPath(k)).toString('base64')}`); return refCache.get(k); };
  let spent = 0; let done = 0; let failed = 0; let stop = null;
  const queue = [...todo];
  const one = async (s) => {
    fs.writeFileSync(path.join(out, 'prompts', `${s.id}.txt`), s.prompt);
    if (flag('dry-run')) return;
    const refs = flag('noref') ? {} : { image_url: refKeys(s).map(dataUri) };
    const { img, cost } = await withRetries(() => callApi(s.prompt, key, { resolution: '1K', negative_prompt: NEGATIVE_V2, ...refs }));
    spent += cost;
    const raw = path.join(out, 'raw', `${s.id}.png`);
    const tmp = path.join(os.tmpdir(), `v2-${process.pid}-${Math.random().toString(36).slice(2)}.img`);
    fs.writeFileSync(tmp, img);
    execFileSync('magick', [tmp, '-resize', '512x512', '-strip', raw]);
    fs.rmSync(tmp);
    postprocess(raw, path.join(out, 'post', `${s.id}.png`), { ...s, inks: iconInks(s) });
    done += 1;
    console.log(`ok   ${s.id}  cost=${cost}  (${done}/${todo.length})`);
  };
  const worker = async () => {
    for (;;) {
      const s = queue.shift();
      if (!s || stop) return;
      if (spent >= maxCost) { stop = `teto de custo ${maxCost} atingido`; return; }
      try { await one(s); } catch (e) {
        failed += 1;
        console.log(`FAIL ${s.id}: ${String(e.message).slice(0, 160)}`);
        if (e instanceof Fatal) stop = `erro de crédito/autenticação: ${e.message.slice(0, 120)}`;
      }
    }
  };
  await Promise.all(Array.from({ length: Number(opt('concurrency', 1)) }, worker));
  console.log(`V2_DONE ok=${done} falhas=${failed} custo=US$${spent.toFixed(4)}${stop ? ` PAROU: ${stop}` : ''}`);
  if (stop) process.exitCode = 2;
}

// ---------- modo folha: uma chamada por folha, recorte por célula (partes puras em sheet.mjs) ----------
const SHEET_MODEL = process.env.CF_IMAGE_MODEL || 'gpt-image-2.5-sunburst';
const SHEET_QUALITY = process.env.CF_IMAGE_QUALITY || 'low'; // nunca `auto`: US$ 0.087 por imagem contra 0.0097
const SHEET_COST = Number(process.env.CF_ICON_SHEET_COST ?? 0.0097); // estimativa por folha; o que vale é o `cost` do gateway

function planSheets(specs) {
  // um ícone por skill: os que já estão no atlas vêm de allSpecs; os outros entram aqui (só os que têm sujeito escrito)
  const have = new Set(specs.map((s) => s.id));
  const perSkill = applyV2(abilitySpecs().filter((s) => !have.has(s.id)), { lenient: true });
  const missing = perSkill.filter((s) => s.noSubject);
  const ids = opt('ids', null) ? new Set(String(opt('ids')).split(',')) : null;
  const pool = [...specs, ...perSkill.filter((s) => !s.noSubject)].filter((s) => !ids || ids.has(s.id));
  const groups = sheetGroups(pool, readFamilies());
  const names = ids ? [...groups.keys()] : pickGroups(groups, String(opt('group', 'all')));
  const waiting = missing.filter((s) => names.some((g) => g === `${s.key}-skills` || (g === 'skills-shared' && !s.race)));
  if (waiting.length) console.log(`aviso: ${waiting.length} skill(s) desses grupos sem sujeito em subjects.tsv ficam de fora: ${waiting.slice(0, 8).map((s) => s.id).join(', ')}${waiting.length > 8 ? '…' : ''}`);
  // cor dominante por ícone (dominant.mjs): efeito da skill, paleta do modelo, unidade que o prédio treina
  const fams = readFamilies(); const accents = readAccents();
  const all = [...specs, ...perSkill];
  const keyByName = new Map(all.filter((s) => ['unit', 'summon'].includes(s.cat)).map((s) => [s.name, s.id.slice(s.cat.length + 1)]));
  const ctx = {
    unitAccents: readUnitAccents(),
    accentOf: (id) => accents.get(fams.get(id))?.accent ?? null,
    buildingAbility: new Map(perSkill.flatMap((s) => s.owners.map((o) => [o, s]))),
    ownerKey: (name) => keyByName.get(name),
  };
  const plan = [];
  for (const g of names) {
    const list = groups.get(g);
    const kind = kindOf(g);
    let at = 0;
    layoutSheets(list.length, Number(opt('cols', 5)), Number(opt('rows', 6))).forEach((l, k) => {
      const cells = list.slice(at, at + l.count).map((s) => ({ id: s.id, spec: s, subject: effectiveSubject(s.id) }));
      at += l.count;
      const first = cells[0].spec;
      // moldura: a tinta de acento da raça (a 3ª), igual na folha toda; folha neutra = latão
      const frame = first.race ? [iconInks(first)[2][0], `${first.race} faction ink`] : ['#B08D3C', 'brass'];
      const dom = assignDominant(cells.map((c) => candidates(c.spec, ctx)), MAX_SHARE, cells.map((c) => nameColours(c.spec).length > 0));
      cells.forEach((c, i) => { c.colour = [dom[i], hueBucket(dom[i])]; c.inks = cellInks(dom[i], frame[0]); });
      const hue = hueShare(dom);
      const prompt = buildSheetPrompt({ ...l, kind, frame, cells });
      plan.push({ ...l, group: g, kind, cells, prompt, frame, hue: Number(hue.share.toFixed(2)), hueBucket: hue.bucket, name: `${g}-${k + 1}-${promptHash(prompt).slice(0, 8)}` });
    });
  }
  return plan;
}

function cropCells(sheetPng, p, out) {
  const [W, H] = execFileSync('magick', ['identify', '-format', '%w %h', sheetPng]).toString().split(' ').map(Number);
  const rgb = execFileSync('magick', [sheetPng, '+repage', '-alpha', 'off', '-depth', '8', 'rgb:-'], { maxBuffer: 1 << 27 });
  const grid = detectGrid(rgb, W, H, p.cols, p.rows);
  p.cells.forEach((c, i) => {
    const box = cropBox(grid.cells[i]);
    const raw = path.join(out, 'raw', `${c.id}.png`);
    // o que sobra do fundo da folha no canto arredondado vira fundo da célula: o pós-processo e os portões inundam a partir da borda
    const fill = gutterCorners(rgb, W, box, grid.bg).flatMap((k) => ['-draw', `color ${k % 2 ? box.s - 1 : 0},${k > 1 ? box.s - 1 : 0} floodfill`]);
    execFileSync('magick', [sheetPng, '+repage', '-crop', `${box.s}x${box.s}+${box.x}+${box.y}`, '+repage', '-fuzz', '14%', '-fill', CELL_BG, ...fill, '-resize', '512x512!', '-strip', raw]);
    const post = path.join(out, 'post', `${c.id}.png`);
    postprocess(raw, post, { ...c.spec, inks: c.inks }, flag('bold') ? STROKE_BOLD : STROKE_V2);
    const g = gate(post);
    c.gate = { thin64: Number(g.thin[64].toFixed(2)), pass: !g.failThin && !g.failBg && !g.failAdj };
  });
  return grid;
}

async function generateSheets(specs) {
  const out = path.resolve(String(opt('out', path.join(root, 'artifacts', 'icons-sheets', 'full'))));
  const plan = planSheets(specs);
  const dry = flag('dry-run');
  const maxCost = Number(opt('max-cost', 4));
  for (const d of ['sheets', 'raw', 'post', 'prompts']) fs.mkdirSync(path.join(out, d), { recursive: true });
  console.log('folha\tgrade\tproporção\tcélulas\tUS$ (est.)\tmatiz mais comum');
  for (const p of plan) console.log(`${p.name}\t${p.cols}x${p.rows}\t${p.aspect}\t${p.count}\t${SHEET_COST.toFixed(4)}\t${p.hueBucket} ${Math.round(p.hue * 100)}%${p.count > 2 && p.hue > MAX_SHARE ? ' ACIMA DO TETO' : ''}`);
  const icons = plan.reduce((a, p) => a + p.count, 0);
  console.log(`SHEET_PLAN folhas=${plan.length} ícones=${icons} modelo=${SHEET_MODEL} qualidade=${SHEET_QUALITY} estimativa=US$${(plan.length * SHEET_COST).toFixed(4)} (US$${((plan.length * SHEET_COST) / icons).toFixed(5)}/ícone) teto=US$${maxCost}${dry ? ' (dry-run: sem rede)' : ''}`);
  let spent = 0; let done = 0; let stop = null;
  for (const p of plan) {
    fs.writeFileSync(path.join(out, 'prompts', `${p.name}.txt`), p.prompt);
    if (dry) continue;
    const png = path.join(out, 'sheets', `${p.name}.png`);
    const manifestFile = path.join(out, 'sheets', `${p.name}.json`);
    let cost = fs.existsSync(manifestFile) ? JSON.parse(fs.readFileSync(manifestFile, 'utf8')).cost_usd : 0;
    if (fs.existsSync(manifestFile) && !flag('force') && p.cells.every((c) => fs.existsSync(path.join(out, 'post', `${c.id}.png`)))) { console.log(`pula ${p.name} (pronta)`); continue; }
    if (!fs.existsSync(png) && flag('crop-only')) { console.log(`sem folha ${p.name} (--crop-only: nenhuma chamada)`); continue; }
    if (!fs.existsSync(png)) { // folha existente nunca é sobrescrita nem pedida de novo: prompt novo = hash novo = arquivo novo
      if (spent + SHEET_COST > maxCost) { stop = `teto de custo ${maxCost} seria passado`; break; }
      // ponytail: --ref manda UM ícone de raça como image_url; não testado no sunburst (pode virar edição do ícone): pilotar antes de usar
      const ref = flag('ref') ? { image_url: `data:image/png;base64,${fs.readFileSync(refPath(p.cells[0].spec.race ? p.cells[0].spec.key : 'mech')).toString('base64')}` } : {};
      try {
        const r = await withRetries(() => callApi(p.prompt, apiKey(), { model: SHEET_MODEL, quality: SHEET_QUALITY, aspect_ratio: p.aspect, resolution: String(opt('resolution', '2K')), ...ref }));
        cost = r.cost; spent += cost;
        const tmp = path.join(os.tmpdir(), `sheet-${process.pid}-${p.name}.img`);
        fs.writeFileSync(tmp, r.img);
        execFileSync('magick', [tmp, '-strip', png]);
        fs.rmSync(tmp);
      } catch (e) {
        console.log(`FAIL ${p.name}: ${String(e.message).slice(0, 160)}`);
        if (e instanceof Fatal) { stop = `erro de crédito/autenticação: ${e.message.slice(0, 120)}`; break; }
        continue;
      }
    }
    const grid = cropCells(png, p, out);
    fs.writeFileSync(manifestFile, `${JSON.stringify(sheetManifest({ sheet: p.name, group: p.group, model: SHEET_MODEL, quality: SHEET_QUALITY, cols: p.cols, rows: p.rows, aspect: p.aspect, prompt: p.prompt, cost, grid, cells: p.cells, frame: p.frame, hue: p.hue }), null, 1)}\n`);
    done += 1;
    console.log(`ok   ${p.name}  cost=${cost}  grade=${grid.detected.x && grid.detected.y ? 'detectada' : 'NOMINAL'}  portões=${p.cells.filter((c) => c.gate.pass).length}/${p.count}`);
  }
  if (!dry) console.log(`SHEET_DONE folhas=${done} custo=US$${spent.toFixed(4)}${stop ? ` PAROU: ${stop}` : ''}`);
  if (stop) process.exitCode = 2;
}

// <from>/post -> assets/icons/png/<cat>/<id>.png (128 px, paleta de 128 cores) e estado (hash do prompt v2, hash do PNG, custo).
function install(specs) {
  const from = path.resolve(String(opt('from', path.join(root, 'artifacts', 'icons-v2', 'full'))));
  const state = readState();
  // folhas: o manifesto de cada folha dá o modelo e o custo real rateado por ícone; inclui os ícones por skill
  const sheetDir = path.join(from, 'sheets');
  const bySheet = new Map();
  if (fs.existsSync(sheetDir)) for (const f of fs.readdirSync(sheetDir).filter((x) => x.endsWith('.json')).sort()) {
    const m = JSON.parse(fs.readFileSync(path.join(sheetDir, f), 'utf8'));
    for (const c of m.cells) bySheet.set(c.id, { cost: m.cost_per_icon_usd, model: `${m.model}-${m.quality}+${m.group.startsWith('emblem-') ? 'emblem+sheet' : 'sheet'}` });
  }
  if (bySheet.size) {
    const have = new Set(specs.map((s) => s.id));
    specs = [...specs, ...applyV2(abilitySpecs().filter((s) => !have.has(s.id)), { lenient: true }).filter((s) => !s.noSubject)];
  }
  let n = 0; let skipped = 0;
  for (const s of specs.filter((x) => !x.fixed)) {
    const src = path.join(from, 'post', `${s.id}.png`);
    if (!fs.existsSync(src)) { skipped += 1; continue; }
    const dest = path.join(iconsDir, relOf(s, 'png', 'png'));
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    execFileSync('magick', [src, '-resize', '128x128', '-colors', '128', '-define', 'png:compression-level=9', '-strip', `PNG8:${dest}`]);
    const sh = bySheet.get(s.id);
    state.set(s.id, { promptHash: s.promptHash, pngSha: sha(fs.readFileSync(dest)), cost: sh ? sh.cost : COST_PER_CALL, model: sh ? sh.model : '' });
    n += 1;
  }
  writeState(state);
  console.log(`INSTALL_OK ${n} ícones (${skipped} sem pós: mantêm o PNG atual)`);
}

// ---------- modo emblema (tools/icon_art/emblem.mjs): folhas quadradas, fundo preto sem moldura, referência = ícones de raça ----------
// node tools/icon_art/gen_icon_art.mjs emblem --group undead-units,undead-buildings,undead-skills|--ids a,b --out <dir> [--refs undead,naga,orc]
//      [--max-cost USD] [--dry-run] [--crop-only]   # NÃO instala; folha que já existe só é recortada de novo
async function generateEmblems() {
  const overrides = readEmblemSubjects();
  const out = path.resolve(String(opt('out', path.join(root, 'artifacts', 'icons-emblem', 'full'))));
  const refs = String(opt('refs', 'undead,naga,orc,mech')).split(',').filter(Boolean);
  const maxCost = Number(opt('max-cost', 0.15));
  for (const d of ['sheets', 'raw', 'post', 'prompts']) fs.mkdirSync(path.join(out, d), { recursive: true });
  // referência: 4 ícones de raça numa imagem quadrada de fundo preto (só leitura; os ícones de raça nunca são editados)
  const refFile = path.join(out, 'ref.png');
  if (refs.length && !fs.existsSync(refFile)) execFileSync('magick', ['montage', ...refs.map(refPath), '-font', '/System/Library/Fonts/Supplemental/Arial.ttf', '-tile', '2x2', '-geometry', '512x512+0+0', '-background', EMBLEM_BG, refFile]);
  // os grupos, a ordem e a cor de acento vêm do plano das folhas (--group/--ids); emblem_subjects.tsv ganha quando tem a linha
  const groups = new Map();
  for (const p of planSheets(applyAccents(base))) groups.set(p.group, [...(groups.get(p.group) ?? []), ...p.cells.map((c) => ({ ...c, kind: p.kind }))]);
  let spent = 0; let stop = null; let total = 0; let pass = 0;
  for (const [g, list] of groups) {
    if (stop) break;
    const inks = bodyInks(list[0].spec.race ? iconInks(list[0].spec) : []);
    // prédios: referência = o ícone da raça + 3 ícones ANTIGOS de prédio da mesma raça (--old-buildings <dir com <id>.png>)
    let groupRef = refFile;
    const oldDir = opt('old-buildings', null);
    if (list[0].kind === 'building' && oldDir && list[0].spec.race) {
      const olds = [0, Math.floor(list.length / 2), list.length - 1].map((i) => path.join(path.resolve(String(oldDir)), `${list[i].id.slice(9)}.png`)).filter((f) => fs.existsSync(f));
      groupRef = path.join(out, `ref-${g}.png`);
      if (!fs.existsSync(groupRef)) execFileSync('magick', ['montage', refPath(list[0].spec.key), ...olds, '-font', '/System/Library/Fonts/Supplemental/Arial.ttf', '-tile', '2x2', '-geometry', '512x512+0+0', '-background', EMBLEM_BG, groupRef]);
    }
    // <out>/ref-<grupo>.png já posto ali (ícone da raça + emblemas da mesma raça que NÃO estão sendo refeitos) ganha da referência geral
    if (fs.existsSync(path.join(out, `ref-${g}.png`))) groupRef = path.join(out, `ref-${g}.png`);
    for (const [k, chunk] of emblemSheets(list).entries()) {
      const cells = chunk.map((c) => { const o = overrides.get(c.id); return { id: c.id, subject: o ? o.subject : autoEmblemSubject(c.subject, c.kind), accent: o ? o.accent : c.colour }; });
      const prompt = buildEmblemPrompt({ n: 4, cells, refs: refs.length, kind: chunk[0].kind, inks });
      const name = `emblem-${g}-${k + 1}-${promptHash(prompt).slice(0, 8)}`;
      fs.writeFileSync(path.join(out, 'prompts', `${name}.txt`), prompt);
      const png = path.join(out, 'sheets', `${name}.png`);
      const manifestFile = path.join(out, 'sheets', `${name}.json`);
      if (flag('dry-run')) { console.log(`${name}\t${cells.length} emblemas`); continue; }
      let cost = fs.existsSync(manifestFile) ? JSON.parse(fs.readFileSync(manifestFile, 'utf8')).cost_usd : 0;
      if (fs.existsSync(manifestFile) && !flag('force') && cells.every((c) => fs.existsSync(path.join(out, 'post', `${c.id}.png`)))) { console.log(`pula ${name} (pronta)`); continue; }
      if (!fs.existsSync(png)) {
        if (flag('crop-only')) continue;
        if (spent + 2 * SHEET_COST > maxCost) { stop = `teto de custo ${maxCost} seria passado`; break; }
        try {
          const ref = refs.length ? { image_url: `data:image/png;base64,${fs.readFileSync(groupRef).toString('base64')}` } : {};
          const r = await withRetries(() => callApi(prompt, apiKey(), { model: SHEET_MODEL, quality: SHEET_QUALITY, aspect_ratio: '1:1', resolution: '2K', ...ref }));
          cost = r.cost; spent += cost;
          const tmp = path.join(os.tmpdir(), `emblem-${process.pid}.img`);
          fs.writeFileSync(tmp, r.img);
          execFileSync('magick', [tmp, '-strip', png]);
          fs.rmSync(tmp);
        } catch (e) {
          console.log(`FAIL ${name}: ${String(e.message).slice(0, 200)}`);
          if (e instanceof Fatal) { stop = `erro de crédito/autenticação: ${e.message.slice(0, 120)}`; break; }
          continue;
        }
      }
      const boxes = cropEmblems(png, cells, out);
      fs.writeFileSync(manifestFile, `${JSON.stringify({ sheet: name, group: `emblem-${g}`, model: SHEET_MODEL, quality: SHEET_QUALITY, cols: 4, rows: 4, refs, prompt_hash: promptHash(prompt), cost_usd: cost, cost_per_icon_usd: Number((cost / cells.length).toFixed(6)), cells: cells.map((c, i) => ({ cell: i + 1, id: c.id, accent: c.accent[0], box: boxes[i], gate: c.gate })) }, null, 1)}\n`);
      total += cells.length; pass += cells.filter((c) => c.gate.pass).length;
      console.log(`ok   ${name}  cost=${cost}  portões=${cells.filter((c) => c.gate.pass).length}/${cells.length}`);
    }
  }
  console.log(`EMBLEM_DONE custo=US$${spent.toFixed(4)} portões=${pass}/${total}${stop ? ` PAROU: ${stop}` : ''}`);
}

// Recorte sem moldura: divisas da grade nas faixas mais vazias; cada emblema é aparado, centrado e posto a ~88% da
// célula sobre o fundo exato. NÃO passa pelo pós-processo de chapas: o contorno creme e as tintas ficam como vieram.
function cropEmblems(png, cells, out) {
  const [W, H] = execFileSync('magick', ['identify', '-format', '%w %h', png]).toString().split(' ').map(Number);
  // folha com fundo TRANSPARENTE (o gateway às vezes devolve RGBA): achata sobre o fundo do emblema; `-alpha off` sozinho
  // mostrava a cor escondida dos pixels transparentes (cinza-pardo) e o recorte por manchas errava as caixas
  const rgb = execFileSync('magick', [png, '+repage', '-background', EMBLEM_BG, '-alpha', 'remove', '-alpha', 'off', '-depth', '8', 'rgb:-'], { maxBuffer: 1 << 27 });
  const col = new Uint32Array(W); const row = new Uint32Array(H); const ink = new Uint8Array(W * H);
  for (let y = 0; y < H; y += 1) for (let x = 0; x < W; x += 1) { const i = 3 * (y * W + x); if (Math.max(rgb[i], rgb[i + 1], rgb[i + 2]) < 48) { col[x] += 1; row[y] += 1; } else ink[y * W + x] = 1; }
  // primeiro pelas manchas (o modelo desenha maior que a célula em folha de poucos emblemas), da folga maior para a menor
  // (emblemas encostados só se separam com folga pequena); nenhuma bate com o nº de células = grade
  const boxes = [8, 6, 4, 3].reduce((b, step) => b ?? blobBoxes(ink, W, H, cells.length, step), null) ?? gridCells(snapBoundaries(col, 4), snapBoundaries(row, 4), cells.length);
  cells.forEach((c, i) => {
    const b = boxes[i];
    const raw = path.join(out, 'raw', `${c.id}.png`);
    execFileSync('magick', [png, '+repage', '-crop', `${b.w}x${b.h}+${b.x}+${b.y}`, '+repage', '-strip', raw]);
    const post = path.join(out, 'post', `${c.id}.png`);
    // o pós sai da célula SEM as migalhas do vizinho (ponta de asa que entra pela borda da caixa); o raw fica como veio
    const clean = Buffer.alloc(3 * b.w * b.h);
    for (let y = 0; y < b.h; y += 1) rgb.copy(clean, 3 * y * b.w, 3 * ((b.y + y) * W + b.x), 3 * ((b.y + y) * W + b.x + b.w));
    for (const j of borderCrumbs(ink, W, b)) clean.set(hexToRgb(EMBLEM_BG), 3 * j);
    execFileSync('magick', ['-size', `${b.w}x${b.h}`, '-depth', '8', 'rgb:-', '-bordercolor', EMBLEM_BG, '-border', '4', '-fuzz', '9%', '-fill', EMBLEM_BG, '-draw', 'color 0,0 floodfill', '-trim', '+repage', '-filter', 'Lanczos', '-resize', '452x452', '-background', EMBLEM_BG, '-gravity', 'center', '-extent', '512x512', '-strip', post], { input: clean });
    const gt = gate(post);
    const cut = boxCut(ink, W, H, b);     // a caixa fatiou o emblema (a grade nominal no lugar das manchas): não instalar
    if (cut.length) console.log(`CORTE ${c.id}: a caixa corta o desenho (${cut.join(', ')})`);
    c.gate = { thin64: Number(gt.thin[64].toFixed(2)), pass: !gt.failThin && !gt.failBg && !gt.failAdj && !cut.length, ...(cut.length ? { cut } : {}) };
  });
  return boxes;
}

const base = applyV2(allSpecs());
const specs = flag('accent') || cmd === 'install' ? applyAccents(base) : base; // install: os ícones com acento gravam o hash do prompt com acento
if (cmd === 'prompts') { writePrompts(specs); console.log(`PROMPTS_OK ${specs.filter((s) => !s.fixed).length}`); }
else if (cmd === 'v2') await generateV2(specs);
else if (cmd === 'sheet') await generateSheets(applyAccents(base));
else if (cmd === 'install') install(specs);
else if (cmd === 'emblem') await generateEmblems();
else { console.error('uso: gen_icon_art.mjs prompts | v2 --out dir [--ids a,b] [--concurrency N] [--max-cost USD] | sheet --group g [--dry-run] | install --from dir'); process.exit(1); }
