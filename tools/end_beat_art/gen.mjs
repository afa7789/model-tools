// Arte da abertura do fim (render/EndBeatView.cpp): o papel militar, a moldura do carimbo e a medalha, gerados por
// IA no gateway ppq com o modelo barato da casa ($CF_IMAGE_MODEL / $CF_IMAGE_QUALITY, padrão gpt-image-2.5-sunburst
// low, ~US$ 0,01 por imagem) e cozidos em pixel art (fundo recortado, escala de 1 px de arte = 2 px lógicos, paleta
// curta, sem pontilhado). NENHUM texto na imagem: a palavra do carimbo é desenhada no jogo, no idioma do jogador.
// A chave NUNCA é impressa nem gravada (PPQ_API_KEY, senão provider.ppq.options.apiKey em
// ~/.config/opencode/opencode.json).
//
//   node tools/end_beat_art/gen.mjs gen [--only paper,stamp,medal] [--force] [--max-cost 1]
//        -> artifacts/endbeat-art/raw/<id>.png + prompts/<id>.txt (já existe = não pede de novo; --force pede)
//   node tools/end_beat_art/gen.mjs cook [--only ...]
//        -> assets/ui/endbeat/<id>.px.png (o que o jogo lê; determinístico a partir do raw)
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { GAME } from '../game_root.mjs';

const root = GAME; // the game checkout (tools/game_root.mjs)
const work = path.join(root, 'artifacts', 'endbeat-art');
const outDir = path.join(root, 'assets', 'ui', 'endbeat');
const ENDPOINT = 'https://api.ppq.ai/v1/images/generations';
const MODEL = process.env.CF_IMAGE_MODEL || 'gpt-image-2.5-sunburst';
const QUALITY = process.env.CF_IMAGE_QUALITY || 'low';
const COST = 0.0097; // estimativa por imagem; o que vale é o `cost` do gateway
const args = process.argv.slice(2);
const opt = (name, dflt) => { const i = args.indexOf(`--${name}`); return i < 0 ? dflt : (args[i + 1] ?? true); };

const STYLE = 'Drawn like the stencil insignia of a 1920s-40s trench-war army: flat colour fills in a few muted inks, a hand-cut, slightly wobbly black (#171717) outline, slight print misregistration, no gradients, no glow, no photo, no 3D render. Absolutely NO writing anywhere: no letters, no numbers, no words, no signatures, no symbols that look like text.';

// Cada peça: prompt, proporção pedida, fundo a recortar e o tamanho final em px de arte (o jogo desenha 2x).
const PIECES = {
  paper: {
    aspect: '3:2',
    key: '#FF00FF',
    size: '320x224',
    colors: 20,
    prompt: `ONE single sheet of aged military field-dispatch paper seen flat from straight above, almost filling the frame, landscape. Cream (#E8D7AE) paper with darker tan worn edges, a slightly torn bottom edge, two faint fold creases, a small rusty paper clip on the top-left corner and an empty boxed header band near the top; faint ruled lines, all EMPTY. ${STYLE} The background around the sheet is plain flat pure magenta (#FF00FF), nothing else.`,
  },
  stamp: {
    aspect: '16:9',
    key: null, // tinta preta no branco: vira máscara branca (o jogo tinge)
    size: '200x84',
    colors: 2,
    prompt: 'An EMPTY rectangular rubber-stamp impression seen straight on, not rotated: a thick outer border and a thin inner border with rounded corners, pressed unevenly, the ink worn, patchy and broken like a real rubber stamp on paper, a few ink specks. The middle of the frame is completely EMPTY. Pure black ink (#000000) only, on a plain flat white (#FFFFFF) background. Absolutely NO writing: no letters, no numbers, no words, no stars, no symbols inside.',
  },
  medal: {
    aspect: '2:3',
    key: '#FF00FF',
    size: '48x72',
    colors: 16,
    prompt: `ONE military campaign medal, front view, centred, the whole medal visible: a short vertical ribbon with stripes in rust red (#7E3420) and cream (#E8D7AE) on a small brass bar clasp, and below it a round brass medal (#B08D3C, darker #6E5420 rim) with a raised five-point star in relief and a laurel rim. Big simple shapes, readable at 40 pixels. Cream outer outline around the whole silhouette and a black line inside it. One small bright accent: the star in warm gold (#F2C84B). ${STYLE} The background is plain flat pure magenta (#FF00FF), nothing else.`,
  },
};

const only = opt('only', null) ? new Set(String(opt('only')).split(',')) : null;
const ids = Object.keys(PIECES).filter((id) => !only || only.has(id));

function apiKey() {
  if (process.env.PPQ_API_KEY) return process.env.PPQ_API_KEY;
  const cfg = path.join(os.homedir(), '.config', 'opencode', 'opencode.json');
  if (fs.existsSync(cfg)) return JSON.parse(fs.readFileSync(cfg, 'utf8')).provider.ppq.options.apiKey;
  throw new Error('sem PPQ_API_KEY no ambiente e sem opencode.json');
}

async function callApi(prompt, aspect) {
  const body = JSON.stringify({ model: MODEL, quality: QUALITY, prompt, aspect_ratio: aspect, resolution: '1K', n: 1 });
  const res = await fetch(ENDPOINT, { method: 'POST', body, headers: { Authorization: `Bearer ${apiKey()}`, 'Content-Type': 'application/json' }, signal: AbortSignal.timeout(300000) });
  const text = await res.text();
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${text.slice(0, 200)}`);
  const r = JSON.parse(text);
  const item = r.data?.[0];
  const img = item?.b64_json ? Buffer.from(item.b64_json, 'base64') : Buffer.from(await (await fetch(item.url, { signal: AbortSignal.timeout(120000) })).arrayBuffer());
  return { img, cost: Number(r.cost ?? COST) };
}

async function gen() {
  for (const d of ['raw', 'prompts']) fs.mkdirSync(path.join(work, d), { recursive: true });
  const maxCost = Number(opt('max-cost', 1));
  let spent = 0;
  for (const id of ids) {
    const p = PIECES[id];
    const raw = path.join(work, 'raw', `${id}.png`);
    fs.writeFileSync(path.join(work, 'prompts', `${id}.txt`), p.prompt);
    if (fs.existsSync(raw) && !args.includes('--force')) { console.log(`pula ${id} (já existe)`); continue; }
    if (spent + COST > maxCost) { console.log(`PAROU: teto US$${maxCost}`); break; }
    const r = await callApi(p.prompt, p.aspect);
    spent += r.cost;
    if (fs.existsSync(raw)) fs.renameSync(raw, path.join(work, 'raw', `${id}.${Date.now()}.png`)); // a anterior fica
    const tmp = path.join(os.tmpdir(), `endbeat-${process.pid}-${id}.img`);
    fs.writeFileSync(tmp, r.img);
    execFileSync('magick', [tmp, '-strip', raw]);
    fs.rmSync(tmp);
    console.log(`ok   ${id}  cost=${r.cost}`);
  }
  console.log(`GEN_DONE modelo=${MODEL}-${QUALITY} custo=US$${spent.toFixed(4)}`);
}

// Recorte do fundo, escala de pixel (cabe em `size`, sem deformar) e paleta: alfa binário, sem pontilhado.
function cook() {
  fs.mkdirSync(outDir, { recursive: true });
  for (const id of ids) {
    const p = PIECES[id];
    const raw = path.join(work, 'raw', `${id}.png`);
    if (!fs.existsSync(raw)) { console.log(`sem ${raw}`); continue; }
    const out = path.join(outDir, `${id}.px.png`);
    const [w, h] = p.size.split('x');
    // carimbo: a caixa da moldura sem os respingos soltos (mediana apaga os pontinhos antes de medir)
    const box = p.key ? null : execFileSync('magick', [raw, '-colorspace', 'Gray', '-statistic', 'Median', '9x9', '-threshold', '50%', '-format', '%@', 'info:']).toString().trim();
    const cut = p.key
      ? ['-fuzz', '30%', '-transparent', p.key, '-trim', '+repage']
      : ['-crop', box, '+repage', '-colorspace', 'Gray', '-negate', '-background', 'white', '-alpha', 'shape'];
    execFileSync('magick', [raw, '-alpha', 'set', ...cut, '-filter', 'Box', '-resize', `${w}x${h}`,
      '-channel', 'A', '-threshold', '50%', '+channel', '-dither', 'None', '-colors', String(p.colors),
      '-define', 'png:exclude-chunks=date,time', '-strip', `PNG32:${out}`]);
    console.log(`cozido ${path.relative(root, out)} (${p.size}, ${p.colors} cores)`);
  }
}

if (args[0] === 'gen') await gen();
else if (args[0] === 'cook') cook();
else console.log('uso: node tools/end_beat_art/gen.mjs gen|cook [--only paper,stamp,medal] [--force] [--max-cost 1]');
