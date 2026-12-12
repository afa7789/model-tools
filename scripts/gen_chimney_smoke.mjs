// Gerador de assets/chimney_smoke.tsv: de onde sai a fumaça de cada prédio (chaminé, fornalha, escape, alambique,
// respiro), lido dos nomes dos nós/malhas dos GLBs de assets/buildings. Só builtins do Node.
//
// Uso:
//   node scripts/gen_chimney_smoke.mjs          # (re)escreve a tabela
//   node scripts/gen_chimney_smoke.mjs --check  # compara com o disco; CHIMNEY_OK ou exit 1
//
// Regra da âncora (coordenadas do Blender: x frente, y lado, z alto; as mesmas de kGlows em BuildingAnim):
//   1. o prédio tem a fumaça modelada (malha `smoke`/`orc_smoke`, bolhas de barro empilhadas sobre a chaminé):
//      cada pilha vira uma âncora no TOPO da bolha de cima, e a fumaça animada continua a coluna parada;
//   2. senão, a peça nomeada da lista VENTS (boca da chaminé, respiro, funil): o topo do componente mais alto.
// A junção por material do exportador dá à malha o nome do 1º objeto juntado, então a lista VENTS é por prédio
// (conferida a olho nas fotos de artifacts/review/fx-projectiles/).
import fs from 'node:fs';
import path from 'node:path';
import { GAME } from '../tools/game_root.mjs';

const ROOT = GAME; // the game checkout (tools/game_root.mjs)
const OUT = path.join(ROOT, 'assets/chimney_smoke.tsv');
const STATIC_SMOKE = /^(orc_)?smoke$/;
const CLUSTER = 0.4; // bolhas a menos disto (no plano) são da mesma pilha
const MAX_ANCHORS = 4;

// Prédio sem fumaça modelada: malha (nome do nó ou da malha) cuja peça mais alta é a boca.
const VENTS = {
    h07A : /exhaust/,        // desert: escapamento
    n02O : /stack_hole/,     // desert: chaminé da fornalha
    h070 : /vent_pipe/,      // elf: respiro
    h09X : /vent/,           // elf: respiro de vapor
    h000 : /^stack$/,        // human: chaminé
    h00K : /^still$/,        // human: alambique
    h07U : /steam/,          // human: vapor
    h020 : /forge_coal/,     // naga: forja
    h00S : /stack_hole/,     // night elf
    h03D : /stack_hole/,     // night elf
    h03K : /^stack$/,        // northern: chaminé
    h03J : /still_pot/,      // northern: alambique
    h06L : /still_copper$/,  // northern: alambique de cobre
    h047 : /vent_mound/,     // northern: respiro do cogumelo
    h029 : /stack_hole/,     // orc: chaminé da forja (a fumaça modelada fica no respiro: os dois saem)
    h02U : /stack_hole/,     // orc
    h07Q : /cauldron_brew/,  // orc: caldeirão
    h02I : /cauldron_brew/,  // orc: caldeirão
    h01Q : /stack_hole/,     // undead
    h01T : /stack_hole/,     // undead
    h055 : /stack_hole/,     // undead
    h01O : /^vent$/,         // undead: fornalha da torre
    h03M : /^vent$/,         // undead
    h056 : /furnace_cap/,    // undead: fornalha
    h04L : /bubble/,         // corrupted: bacia de seiva (miasma)
    h04N : /bubble/,         // corrupted
    h04K : /basin_sap/,      // corrupted
};

// Boca escolhida a olho quando a malha mais alta engana (Blender): a Celestial Chi Tower tem a caldeira auxiliar no
// pé; o topo do `stack_foot` é o orbe da torre, não chaminé. A Temple of Storm (n03A) ficou de fora: o `stack` dela é
// a coluna do cristal.
const ANCHORS = {
    h07V : [ {x : 0.65, y : -1.20, top : 0.72} ], // tampa da caldeira auxiliar (bloco de cobre, na frente)
    h083 : [ {x : 0.65, y : -1.20, top : 0.72} ],
};

// Cor e jeito da fumaça por raça (pasta de assets/buildings), com exceções por prédio. A fumaça de barro modelada
// é cinza-clara (material smoke ~c8c8c2): quem a tem fica com `smoke`, que continua a coluna no mesmo tom; a
// fuligem (cinza-médio) sai de boca sem fumaça modelada (kindOf).
const KIND_BY_RACE = {
    chaos : 'brimstone', corrupted : 'miasma', desert : 'smoke', elemental : 'smoke', elf : 'steam',
    human : 'smoke', mech : 'smoke', naga : 'steam', nature : 'smoke', nightelf : 'spirit', northern : 'steam',
    orc : 'smoke', 'pandaren-empire' : 'steam', undead : 'spirit',
};
const KIND_BY_ID = {h00K : 'steam', h07U : 'steam'};

function readGlb(file) {
    const buf = fs.readFileSync(file);
    const jlen = buf.readUInt32LE(12);
    const json = JSON.parse(buf.subarray(20, 20 + jlen).toString('utf8'));
    const binStart = 20 + jlen + 8;
    return {json, bin : buf.subarray(binStart, binStart + buf.readUInt32LE(20 + jlen))};
}

function mul(a, b) {
    const o = new Array(16).fill(0);
    for (let c = 0; c < 4; c++)
        for (let r = 0; r < 4; r++)
            for (let k = 0; k < 4; k++) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k];
    return o;
}

function trs(n) {
    if (n.matrix) return n.matrix;
    const [tx, ty, tz] = n.translation ?? [ 0, 0, 0 ];
    const [x, y, z, w] = n.rotation ?? [ 0, 0, 0, 1 ];
    const [sx, sy, sz] = n.scale ?? [ 1, 1, 1 ];
    const r = [
        1 - 2 * (y * y + z * z), 2 * (x * y + z * w), 2 * (x * z - y * w), 0, 2 * (x * y - z * w),
        1 - 2 * (x * x + z * z), 2 * (y * z + x * w), 0, 2 * (x * z + y * w), 2 * (y * z - x * w),
        1 - 2 * (x * x + y * y), 0, 0, 0, 0, 1
    ];
    for (let i = 0; i < 3; i++) {
        r[i] *= sx;
        r[4 + i] *= sy;
        r[8 + i] *= sz;
    }
    r[12] = tx;
    r[13] = ty;
    r[14] = tz;
    return r;
}

function accessor({json, bin}, index) {
    const a = json.accessors[index];
    const view = json.bufferViews[a.bufferView];
    const comps = {SCALAR : 1, VEC2 : 2, VEC3 : 3, VEC4 : 4}[a.type];
    const size = {5126 : 4, 5125 : 4, 5123 : 2, 5121 : 1}[a.componentType];
    const read = {
        5126 : (p) => bin.readFloatLE(p), 5125 : (p) => bin.readUInt32LE(p), 5123 : (p) => bin.readUInt16LE(p),
        5121 : (p) => bin.readUInt8(p)
    }[a.componentType];
    const stride = view.byteStride ?? size * comps;
    const base = (view.byteOffset ?? 0) + (a.byteOffset ?? 0);
    const out = [];
    for (let i = 0; i < a.count; i++)
        for (let c = 0; c < comps; c++) out.push(read(base + i * stride + c * size));
    return out;
}

// Componentes conexos (triângulos + vértices na mesma posição) de uma primitiva, em coordenadas do Blender.
function components(glb, world, prim) {
    const pos = accessor(glb, prim.attributes.POSITION);
    const nv = pos.length / 3;
    const idx = prim.indices !== undefined ? accessor(glb, prim.indices) : [...Array(nv).keys() ];
    const parent = [...Array(nv).keys() ];
    const find = (x) => {
        while (parent[x] !== x) x = parent[x] = parent[parent[x]];
        return x;
    };
    const join = (a, b) => { parent[find(a)] = find(b); };
    for (let t = 0; t + 2 < idx.length; t += 3) {
        join(idx[t], idx[t + 1]);
        join(idx[t], idx[t + 2]);
    }
    const seen = new Map();
    for (let v = 0; v < nv; v++) {
        const key = [ 0, 1, 2 ].map((c) => Math.round(pos[v * 3 + c] * 1000)).join(',');
        if (seen.has(key)) join(v, seen.get(key));
        else seen.set(key, v);
    }
    const comps = new Map();
    for (let v = 0; v < nv; v++) {
        const g = [ 0, 1, 2 ].map((k) => world[k] * pos[v * 3] + world[4 + k] * pos[v * 3 + 1] +
                                       world[8 + k] * pos[v * 3 + 2] + world[12 + k]);
        const b = [ g[0], -g[2], g[1] ]; // glTF (y para cima) -> Blender (z para cima)
        const c = comps.get(find(v)) ?? {lo : [ 1e9, 1e9, 1e9 ], hi : [ -1e9, -1e9, -1e9 ]};
        for (let k = 0; k < 3; k++) {
            c.lo[k] = Math.min(c.lo[k], b[k]);
            c.hi[k] = Math.max(c.hi[k], b[k]);
        }
        comps.set(find(v), c);
    }
    return [...comps.values() ].map((c) => ({x : (c.lo[0] + c.hi[0]) / 2, y : (c.lo[1] + c.hi[1]) / 2, top : c.hi[2]}));
}

// Componentes das malhas cujo nó ou malha casa com `re`.
function partsMatching(glb, re) {
    const {json} = glb;
    const parentOf = {};
    json.nodes.forEach((n, i) => (n.children ?? []).forEach((c) => { parentOf[c] = i; }));
    const worldOf = (i) => (parentOf[i] === undefined ? trs(json.nodes[i]) : mul(worldOf(parentOf[i]), trs(json.nodes[i])));
    const out = [];
    json.nodes.forEach((n, i) => {
        if (n.mesh === undefined) return;
        const mesh = json.meshes[n.mesh];
        if (!re.test(n.name ?? '') && !re.test(mesh.name ?? '')) return;
        for (const prim of mesh.primitives) out.push(...components(glb, worldOf(i), prim));
    });
    return out;
}

// Pilhas de bolhas: agrupa pelo plano e fica com a bolha mais alta de cada pilha.
function stackTops(parts) {
    const tops = [];
    for (const p of [...parts ].sort((a, b) => b.top - a.top)) {
        if (tops.some((t) => Math.hypot(t.x - p.x, t.y - p.y) < CLUSTER)) continue;
        tops.push(p);
    }
    return tops;
}

function anchorsOf(id, glb) {
    if (ANCHORS[id]) return ANCHORS[id];
    const smoke = stackTops(partsMatching(glb, STATIC_SMOKE));
    const vent = VENTS[id] ? partsMatching(glb, VENTS[id]).sort((a, b) => b.top - a.top).slice(0, 1) : [];
    return [...smoke, ...vent.filter((v) => !smoke.some((s) => Math.hypot(s.x - v.x, s.y - v.y) < CLUSTER)) ]
        .slice(0, MAX_ANCHORS);
}

// Fumaça cinza-clara só continua a de barro; boca sem fumaça modelada solta fuligem (cinza-médio), que lê sobre
// pedra clara (Human h000 sumia com a clara).
function kindOf(id, race, glb) {
    const kind = KIND_BY_ID[id] ?? KIND_BY_RACE[race] ?? 'smoke';
    return kind === 'smoke' && !partsMatching(glb, STATIC_SMOKE).length ? 'soot' : kind;
}

const f2 = (v) => (Math.abs(v) < 0.005 ? 0 : v).toFixed(2);

function build() {
    const rows = [];
    const dir = path.join(ROOT, 'assets/buildings');
    for (const race of fs.readdirSync(dir).sort()) {
        const raceDir = path.join(dir, race);
        if (!fs.statSync(raceDir).isDirectory()) continue;
        for (const file of fs.readdirSync(raceDir).filter((f) => f.endsWith('.glb')).sort()) {
            const id = file.slice(0, -4);
            const glb = readGlb(path.join(raceDir, file));
            const anchors = anchorsOf(id, glb);
            if (!anchors.length) continue;
            const kind = kindOf(id, race, glb);
            rows.push([ id, kind, anchors.map((a) => `${f2(a.x)},${f2(a.y)},${f2(a.top)}`).join(';') ].join('\t'));
        }
    }
    return [
        'building_id\tkind\tanchors',
        '# Gerado por scripts/gen_chimney_smoke.mjs do model-tools (não editar à mão). Fumaça de chaminé/fornalha/respiro dos prédios',
        '# (render/ChimneySmoke). kind = smoke | soot | steam | brimstone | miasma | spirit; anchors = x,y,z;... no',
        '# espaço do Blender do GLB (x frente, y lado, z alto), as mesmas coordenadas de kGlows (BuildingAnim).',
        ...rows, ''
    ].join('\n');
}

const text = build();
if (process.argv.includes('--check')) {
    const disk = fs.existsSync(OUT) ? fs.readFileSync(OUT, 'utf8') : '';
    if (disk !== text) {
        console.error('chimney_smoke.tsv desatualizado: rode node scripts/gen_chimney_smoke.mjs');
        process.exit(1);
    }
    console.log('CHIMNEY_OK');
} else {
    fs.writeFileSync(OUT, text);
    console.log(`chimney_smoke.tsv: ${text.split('\n').filter((l) => l && !l.startsWith('#')).length - 1} prédios`);
}
