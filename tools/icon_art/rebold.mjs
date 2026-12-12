// Segunda chance (sem rede) para as células que reprovam nos portões numa rodada de folhas: refaz o pós-processo da
// célula crua com o traço grosso (STROKE_BOLD) e fica com ele só se ENTÃO passar. O manifesto ganha `bold: true`.
// Uso: node tools/icon_art/rebold.mjs <dir da rodada>
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { cellInks } from './dominant.mjs';
import { gate } from './gates.mjs';
import { postprocess, STROKE_BOLD } from './postprocess.mjs';

const dir = path.resolve(process.argv[2]);
const tmp = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'rebold-')), 'c.png');
let tried = 0; let fixed = 0; let total = 0; let pass = 0;
for (const f of fs.readdirSync(path.join(dir, 'sheets')).filter((x) => x.endsWith('.json')).sort()) {
  const file = path.join(dir, 'sheets', f);
  const m = JSON.parse(fs.readFileSync(file, 'utf8'));
  for (const c of m.cells) {
    total += 1;
    if (!c.gate.pass) {
      tried += 1;
      postprocess(path.join(dir, 'raw', `${c.id}.png`), tmp, { id: c.id, inks: cellInks(c.dominant, m.frame) }, STROKE_BOLD);
      const g = gate(tmp);
      if (!g.failThin && !g.failBg && !g.failAdj) {
        fs.copyFileSync(tmp, path.join(dir, 'post', `${c.id}.png`));
        c.gate = { thin64: Number(g.thin[64].toFixed(2)), pass: true };
        c.bold = true;
        fixed += 1;
      }
    }
    pass += c.gate.pass ? 1 : 0;
  }
  fs.writeFileSync(file, `${JSON.stringify(m, null, 1)}\n`);
}
console.log(`REBOLD tentadas=${tried} recuperadas=${fixed} portões=${pass}/${total}`);
