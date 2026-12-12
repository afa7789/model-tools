#!/usr/bin/env node
// Exporta as folhas de sprites dos efeitos de skill a partir do PixelFX (https://github.com/patch-gg/pixelfx,
// MIT), no commit fixado abaixo, conforme data/skill_fx_sprites.tsv:
//
//   node scripts/fetch_fx_sprites.mjs
//
// Clona o PixelFX em build/pixelfx-src (só na 1ª vez), roda o tools/render.mjs dele com --sheet para cada
// efeito (e paleta) da tabela e grava assets/fx/<efeito>.png, assets/fx/sheets.tsv (lido por
// render/SkillFxSheet), a licença e assets/FX_CREDITS.md. As folhas ficam versionadas: o jogo não precisa de
// node nem de rede para rodar.
import { execFileSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { GAME } from "../tools/game_root.mjs";

const ROOT = GAME; // the game checkout (tools/game_root.mjs)
const REPO = "https://github.com/patch-gg/pixelfx";
const COMMIT = "044e12a45dc9cc312cec50ee606dfc98afe5adc2"; // pixelfx 0.3.1
const SRC = join(ROOT, "build/pixelfx-src");
const WORK = join(ROOT, "build/pixelfx-out");
const OUT = join(ROOT, "assets/fx");

const git = (...args) => execFileSync("git", args, { stdio: ["ignore", "pipe", "inherit"] }).toString().trim();
if (!existsSync(join(SRC, ".git"))) git("clone", "--quiet", `${REPO}.git`, SRC);
if (git("-C", SRC, "rev-parse", "HEAD") !== COMMIT) {
  git("-C", SRC, "fetch", "--quiet", "origin", COMMIT);
  git("-C", SRC, "checkout", "--quiet", COMMIT);
}

const rows = readFileSync(join(ROOT, "data/skill_fx_sprites.tsv"), "utf8").split("\n").slice(1)
  .filter((l) => l.trim() && !l.startsWith("#")).map((l) => l.split("\t"));
rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT, { recursive: true });
const lines = ["id\tfile\tcolumns\tframes\tfps\tframeW\tframeH\tpivotX\tpivotY\theight\tspeed\tlift\tperRef\tloop"];
const made = new Map(); // "efeito|paleta" -> { file, meta }
const used = new Map(); // efeito -> nomes que o usam
for (const [id, name, fx, height, speed, lift, perRef, loop, palette] of rows) {
  const key = `${fx}|${palette}`;
  if (!made.has(key)) {
    const base = fx.split("/")[1];
    const file = palette === "-" ? `${base}.png` : `${base}-${name.toLowerCase()}.png`;
    const dir = join(WORK, key.replace(/[^a-z0-9]+/gi, "_"));
    const opts = palette === "-" ? [] : ["--opts", JSON.stringify({ palette: JSON.parse(palette) })];
    execFileSync("node", ["tools/render.mjs", fx, "--sheet", "--no-actor", "--bg", "none", "--out", dir, ...opts],
      { cwd: SRC, stdio: ["ignore", "ignore", "inherit"] });
    copyFileSync(join(dir, fx, `${base}.png`), join(OUT, file));
    made.set(key, { file, meta: JSON.parse(readFileSync(join(dir, fx, `${base}.json`), "utf8")).meta.pixelfx });
  }
  const { file, meta: m } = made.get(key);
  lines.push([id, file, m.columns, m.frames, m.fps, ...m.frameSize, ...m.pivot, height, speed, lift, perRef, loop].join("\t"));
  used.set(fx, [...(used.get(fx) ?? []), name]);
}
writeFileSync(join(OUT, "sheets.tsv"), lines.join("\n") + "\n");
writeFileSync(join(OUT, "LICENSE-pixelfx.txt"),
  `The sprite sheets in this folder are rendered from PixelFX (${REPO}, commit ${COMMIT}).\n\n` +
  readFileSync(join(SRC, "LICENSE"), "utf8") + "\n" + readFileSync(join(SRC, "NOTICE.md"), "utf8"));
writeFileSync(join(ROOT, "assets/FX_CREDITS.md"),
  "# Créditos dos efeitos de skill\n\n" +
  "Gerado por `scripts/fetch_fx_sprites.mjs` do model-tools (`make fx-sprites` no jogo) a partir de `data/skill_fx_sprites.tsv`; não edite à mão.\n\n" +
  `As folhas de sprites em \`assets/fx\` são exportadas do [PixelFX](${REPO}) (commit \`${COMMIT.slice(0, 12)}\`),\n` +
  "licença MIT, Copyright (c) Patch. Partes adaptam os efeitos de Hugo Duprez (Sprite Fusion, MIT) e o Hollow Crown\n" +
  "(rehan-remade, MIT); o texto completo está em `assets/fx/LICENSE-pixelfx.txt`.\n\n" +
  "| efeito do PixelFX | usado em |\n|---|---|\n" +
  [...used].sort().map(([fx, names]) => `| \`${fx}\` | ${names.join(", ")} |`).join("\n") + "\n");
console.log(`FX_SPRITES_OK sheets=${made.size} rows=${rows.length}`);
