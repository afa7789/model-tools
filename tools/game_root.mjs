// The game checkout (castle_fight) that the art tools read and write: same rule as tools/blender/game_paths.py.
//   CF_GAME=<castle_fight checkout>   else the ./game link (scripts/link_game.sh), else ../castle_fight.
// A folder counts when it has data/models.tsv; none -> exit 2 saying what to set. The game's Makefile always passes
// CF_GAME=$(CURDIR), so a game worktree reads and writes its own files.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const TOOL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

function find() {
  const raw = process.env.CF_GAME;
  const candidates = raw ? [path.resolve(raw.replace(/^~(?=\/|$)/, process.env.HOME ?? '~'))] : [path.join(TOOL, 'game'), path.join(TOOL, '..', 'castle_fight')];
  const hit = candidates.find((p) => fs.existsSync(path.join(p, 'data', 'models.tsv')));
  if (hit) return fs.realpathSync(hit);
  console.error(`CF_GAME: no game checkout at ${raw || candidates.join(' or ')} (no data/models.tsv); set CF_GAME=/path/to/castle_fight`);
  process.exit(2);
}

export const GAME = find();
export const GAME_URL = pathToFileURL(`${GAME}/`); // for new URL('assets/...', GAME_URL)
// A module that lives in the game (its icon manifest: tools/icon_art/specs.mjs, prompt_v2.mjs, oklab.mjs...).
export const fromGame = (rel) => import(pathToFileURL(path.join(GAME, rel)).href);
