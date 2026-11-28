// Hands in the front page for Friday 27 November 2026.
// The image is drawn ahead of time by render.py and committed as entry.png;
// this program checks it is a whole PNG within the limits and copies it to the output directory.
import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const source = new URL('./entry.png', import.meta.url);
const bytes = readFileSync(source);

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!PNG_MAGIC.every((b, i) => bytes[i] === b)) throw new Error('entry.png is not a PNG');
if (bytes.length > 1024 * 1024) throw new Error(`entry.png is ${bytes.length} bytes, over 1 MiB`);
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`entry.png is ${width}x${height}, over 1024x1024`);

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, 'entry.png'));
console.log(`wrote ${join(outDir, 'entry.png')} (${width}x${height}, ${bytes.length} bytes)`);
