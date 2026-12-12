// Cor DOMINANTE por ícone (pedido do usuário, 2026-11-18: "tudo da mesma cor" era o defeito do piloto): a raça fica na
// MOLDURA (contorno externo na tinta de acento da raça, igual na folha toda) e cada ícone ganha a cor do seu assunto:
//   - skill: a cor do efeito (família de acento de assets/icons/generic_accents.tsv; Rot/Decay = veneno, nunca fogo);
//   - unidade/builder/invocado: as cores mais vivas da paleta do MODELO (assets/icons/unit_accents.tsv);
//   - prédio: a cor da unidade que ele treina, senão a do efeito da sua skill, senão um material em rodízio.
// `assignDominant` espalha os matizes: nenhuma faixa de matiz passa de MAX_SHARE das células de uma folha.
// Uso: node tools/icon_art/dominant.mjs <lowpoly-pipeline>   -> reescreve assets/icons/unit_accents.tsv (paletas dos .py)
import fs from 'node:fs';
import path from 'node:path';
import { fromGame } from '../game_root.mjs';
const { hexToRgb, rgbToHex, toOklab, withL } = await fromGame('tools/icon_art/oklab.mjs');
const { root } = await fromGame('tools/icon_art/specs.mjs');

export const MAX_SHARE = 0.4;
export const unitAccentsFile = path.join(root, 'assets', 'icons', 'unit_accents.tsv');

const BUCKETS = ['red', 'orange', 'yellow', 'green', 'teal', 'blue', 'violet', 'magenta'];
const chroma = (hex) => { const [, a, b] = toOklab(hexToRgb(hex)); return Math.hypot(a, b); };
/** Faixa de matiz (OKLab) de uma cor; pouco croma = `neutral`. */
export function hueBucket(hex) {
  const [, a, b] = toOklab(hexToRgb(hex));
  if (Math.hypot(a, b) < 0.05) return 'neutral';
  const deg = ((Math.atan2(b, a) * 180) / Math.PI + 360) % 360;
  // limites em graus do matiz OKLab: vermelho ~29, laranja ~55, amarelo ~100, verde ~142, teal ~195, azul ~264, violeta ~305, magenta ~340
  const edges = [42, 78, 118, 165, 220, 285, 322, 360];
  const i = edges.findIndex((e) => deg < e);
  return deg < 10 ? 'magenta' : BUCKETS[i];
}

// material/ofício em rodízio quando o assunto não dá cor (e para espalhar matiz): uma por faixa
export const MATERIALS = ['#6E8FB3', '#C89B3C', '#C4533A', '#3FA796', '#9A6BC4', '#8FA33B', '#D9628C', '#E07A2E'];

// regras por NOME da skill que ganham da família do Effect (o efeito do jogo, não o Effect do motor)
// Cada regra: [nome, cor do efeito, tons vizinhos do MESMO efeito]. A cor do efeito é do usuário ("skills pela cor do
// efeito"; Rot/Decay nunca fogo) e ganha do teto de matiz: folha cheia do mesmo efeito (gelo no Northern) usa um tom
// vizinho; sem tom livre, fica na cor do efeito e a folha passa do teto (o plano avisa).
const NAME_COLOUR = [
  [/^(Rot|Decay|Pestilence|Infection|Infest|Slow Poison|Poison)/, '#9BE02E', '#D2E03C'],
  [/^(Incinerate|Immolation|Liquid Fire|Searing|Firebolt|Meteor|Eruption|Unbound Hellfire|Salamanders)/, '#FF6A1F', '#F2402E', '#FFC02A'],
  [/^(Earthquake|Aftershock|Pulverize|Hardened|Resistant Skin|Sand|Global Sandstorm|Grab Tree)/, '#C8963C', '#C07840'],
  [/^(Gale|Cyclone|Fleetfooted|Agile|Evasion|Echo Step|Whirlwind)/, '#7FD6C2', '#A6E0A0'],
  [/^(Frost|Frigid|Wand of Freezing|Hailstone|Snow|Onset of Winter|Deathly Chill|Loaded Snowball|Explode Snow)/, '#5CC8F5', '#7FE8E0', '#9FB4FF'],
  [/^(Lightning|Charged|Static|Energy Burst|Discharge|Call of Thunder|Thunder)/, '#3CF0F0', '#8FCBFF'],
  [/^(Vampirism|Life Steal|Steal Life|Berserk|Critical|Feral Rage|Ogre Lord)/, '#E0243C', '#E0407F'],
  [/^(Heal|Natures|Rejuvenation|Restoration|Blessing|Devotion|Absolute|Godly|Light|Cleansing|Purification|Replenish|Eternal Crusade|Holy)/, '#FFD75A', '#F6F1E4'],
];
/** Cores do efeito pelo NOME da skill ([cor, ...tons vizinhos]); [] se o nome não diz o efeito. */
export const nameColours = (spec) => (spec.ability ? NAME_COLOUR.find(([re]) => re.test(spec.name))?.slice(1) ?? [] : []);

export function readUnitAccents() {
  if (!fs.existsSync(unitAccentsFile)) return new Map();
  return new Map(fs.readFileSync(unitAccentsFile, 'utf8').split('\n').slice(1).filter(Boolean).map((l) => { const [id, list] = l.split('\t'); return [id, list.split(',').filter(Boolean)]; }));
}

/**
 * Candidatas de cor de um spec, da melhor para a pior. ctx: { unitAccents: Map(key → hex[]), accentOf: (famíliaId) → hex|null,
 * buildingAbility: Map(nome do prédio → spec da skill), ownerKey: (nome) → key do modelo }.
 */
export function candidates(spec, ctx) {
  const unit = (k) => ctx.unitAccents.get(k) ?? [];
  const effect = (s) => [...nameColours(s), ctx.accentOf(s.family ?? s.id)].filter(Boolean);
  if (spec.ability) return [...effect(spec), ...spec.owners.flatMap((o) => unit(ctx.ownerKey(o)))];
  if (spec.cat === 'building') {
    const own = ctx.buildingAbility.get(spec.name);
    return [...(spec.unit ? unit(spec.unit) : []), ...(own ? [nameColours(own)[0], ctx.accentOf(own.family ?? own.id)].filter(Boolean) : [])];
  }
  if (['unit', 'summon', 'builder'].includes(spec.cat)) return unit(spec.cat === 'builder' ? `builder_${spec.id.slice(8)}` : spec.id.slice(spec.cat.length + 1));
  return [ctx.accentOf(spec.id)].filter(Boolean);
}

/**
 * Uma cor por célula, espalhando as faixas de matiz: cada célula leva a primeira candidata cuja faixa ainda não passou
 * do teto; sem candidata livre, o material em rodízio menos usado. As células `pinned` (cor do efeito pelo nome da
 * skill) escolhem primeiro e, sem candidata livre, ficam na 1ª candidata mesmo acima do teto.
 * cells: hex[][] (candidatas por célula) → hex[].
 */
export function assignDominant(cells, maxShare = MAX_SHARE, pinned = []) {
  const cap = Math.max(1, Math.floor(maxShare * cells.length));
  const used = new Map();
  const take = (hex) => { const b = hueBucket(hex); used.set(b, (used.get(b) ?? 0) + 1); return hex; };
  const free = (hex) => (used.get(hueBucket(hex)) ?? 0) < cap;
  const out = [];
  const spare = (i) => [...MATERIALS.slice(i % MATERIALS.length), ...MATERIALS.slice(0, i % MATERIALS.length)].sort((p, q) => (used.get(hueBucket(p)) ?? 0) - (used.get(hueBucket(q)) ?? 0))[0];
  const order = [...cells.keys()].sort((a, b) => Number(Boolean(pinned[b])) - Number(Boolean(pinned[a])));
  for (const i of order) {
    const cand = cells[i];
    out[i] = take(cand.find(free) ?? ((pinned[i] || cells.length === 1) && cand[0] ? cand[0] : spare(i)));
  }
  return out;
}

/** Métrica de variedade: a maior fração de células numa mesma faixa de matiz (alvo: <= MAX_SHARE). */
export function hueShare(hexes) {
  const n = new Map();
  for (const h of hexes) n.set(hueBucket(h), (n.get(hueBucket(h)) ?? 0) + 1);
  const [bucket, count] = [...n].sort((a, b) => b[1] - a[1])[0];
  return { bucket, share: count / hexes.length };
}

/** Tintas do pós-processo de UM ícone: a dominante, um tom mais escuro dela e a tinta da moldura (raça). */
export function cellInks(dominant, frame) {
  const L = toOklab(hexToRgb(dominant))[0];
  return [[dominant, 'dominant'], [withL(dominant, Math.max(0.36, L - 0.2)), 'shade'], [frame, 'frame']];
}

// ---------- tabela de acentos dos modelos (roda uma vez; a saída fica no repositório) ----------
if (process.argv[1] === new URL(import.meta.url).pathname) {
  const dir = path.join(process.argv[2], 'tools', 'blender', 'units');
  const rows = [];
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.py')).sort()) {
    const src = fs.readFileSync(path.join(dir, f), 'utf8');
    const i = src.indexOf('PALETTE');
    if (i < 0) continue;
    const hexes = [...src.slice(i, src.indexOf('}', i)).matchAll(/0x([0-9A-Fa-f]{6})/g)].map((m) => `#${m[1].toUpperCase()}`);
    const seen = new Set();
    const pick = hexes.map((h) => [h, chroma(h), toOklab(hexToRgb(h))[0]]).filter(([, c, L]) => c >= 0.07 && L >= 0.42)
      .sort((a, b) => b[1] - a[1]).filter(([h]) => { const b = hueBucket(h); if (seen.has(b)) return false; seen.add(b); return true; })
      .slice(0, 4).map(([h, , L]) => (L < 0.55 ? withL(h, 0.6) : rgbToHex(hexToRgb(h))));
    rows.push(`${f.slice(0, -3)}\t${pick.join(',')}`);
  }
  fs.writeFileSync(unitAccentsFile, `model\taccents\n${rows.join('\n')}\n`);
  console.log(`unit_accents: ${rows.length} modelos, ${rows.filter((r) => !r.split('\t')[1]).length} sem cor viva`);
}
