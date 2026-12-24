// Draws the picture a link preview shows for each news post (tracker pattern, rule 4.15; John
// 2026-10-18): site/public/news/<file name>-card.png, 1200 by 630. Copied on 2026-12-11 from
// Outrunning Ageing's scripts/social-image.mjs (its main branch), the `--posts` part, which the
// other sibling sites built with the same generator also use. Two changes: the card is drawn in this
// site's own "Glass" colours, the dark skin of site/src/styles/skin.css, with the six-paned window of
// the site's own preview picture (scripts/preview_picture.sh); and the kinds are this site's six.
// The site's own picture, site/public/preview.png, is still drawn by scripts/preview_picture.sh, so
// this script has no mode for it.
//
// Run from the repository root:
//   node scripts/social-image.mjs --posts            every post in site/src/content/news/
//   node scripts/social-image.mjs --posts FILE ...   the posts named
// The commit hook (.githooks/pre-commit) runs it on every post a commit adds or changes, so a
// retitled post cannot be committed with a stale card. It needs `sharp`, which the site generator
// already installs in site/node_modules (run `npm ci` in site/ first). Drawn here and committed,
// never at deploy. The card is the same every time it is drawn from the same post.
//
// What a card holds: the site's name and address; the post's title; a line of News, the date and
// the kind; and the post's `before` and `after` lines, where it has them. No figure is drawn that
// the post does not give in those two lines.
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { readdirSync, readFileSync, mkdirSync } from 'node:fs';
import { basename, join } from 'node:path';

const require = createRequire(new URL('../site/', import.meta.url));
const sharp = require('sharp');

const W = 1200;
const H = 630;
const SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif";
const SERIF = "Georgia, 'Times New Roman', serif";
const MONO = "Menlo, 'SF Mono', Consolas, monospace";
// The dark skin's tokens (site/src/styles/skin.css): dusk blue, warm white, lamplight, glass green.
const C = { bg: '#141826', pane: '#1c2234', text: '#f1ece0', soft: '#d3cec2', muted: '#979fb3', lamp: '#e9b862', glass: '#9bd3cc' };

// This site's kinds, as site/src/lib/news.ts labels them.
const KIND_LABEL = {
  'start-here': 'start here',
  'count-moved': 'the count moved',
  'state-changed': 'where a thing stands changed',
  'entry-added': 'an entry added',
  'method-changed': 'the method changed',
  'story': 'a story from the field',
};
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
function ending(d) { return d % 10 === 1 && d !== 11 ? 'st' : d % 10 === 2 && d !== 12 ? 'nd' : d % 10 === 3 && d !== 13 ? 'rd' : 'th'; }
// "December 11th, 2026", as the site writes a date (site/src/lib/data.ts, longDate).
function longDate(iso) { const [y, m, d] = iso.split('-').map(Number); return `${MONTHS[m - 1]} ${d}${ending(d)}, ${y}`; }

function fm(text) {
  const m = text.match(/^---\n([\s\S]*?)\n---/);
  const d = {};
  if (!m) return d;
  for (const line of m[1].split('\n')) {
    const k = line.match(/^([a-z_]+):\s*(.*)$/);
    if (k) d[k[1]] = k[2].trim().replace(/^"|"$/g, '').replace(/\\"/g, '"');
  }
  return d;
}
function wrapWords(text, max) {
  const lines = [];
  let cur = '';
  for (const w of text.split(/\s+/)) {
    const t = (cur + ' ' + w).trim();
    if (t.length <= max) cur = t;
    else { if (cur) lines.push(cur); cur = w; }
  }
  if (cur) lines.push(cur);
  return lines;
}
const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// The six-paned window of the site's picture, two of its panes lit, drawn small at the top right.
function windowMark(x, y) {
  const w = 96, h = 128, b = 3, gap = 3;
  const pw = (w - 2 * b - gap) / 2, ph = (h - b - 8 - 2 * gap) / 3;
  let panes = '';
  const lit = new Set([0, 3]);
  for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) {
    const i = r * 2 + c;
    panes += `<rect x="${x + b + c * (pw + gap)}" y="${y + b + r * (ph + gap)}" width="${pw}" height="${ph}" fill="${lit.has(i) ? C.lamp : C.pane}"/>`;
  }
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${C.text}"/>${panes}`;
}

function buildPostCard(post) {
  let lines = wrapWords(post.title, 30);
  let size = 56, lead = 68;
  if (lines.length > 3) { lines = wrapWords(post.title, 38); size = 46; lead = 56; }
  lines = lines.slice(0, 4);
  const kicker = `NEWS · ${longDate(post.date).toUpperCase()} · ${(KIND_LABEL[post.kind] || post.kind).toUpperCase()}`;
  const numbersText = post.before && post.after ? `${post.before} to ${post.after}` : (post.after || '');
  const numbers = wrapWords(numbersText, 74).slice(0, 2);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="${C.bg}"/>
<text x="80" y="110" font-family="${SANS}" font-size="25" font-weight="600" letter-spacing="4" fill="${C.lamp}">BEYOND THE WINDOW</text>
${windowMark(W - 80 - 96, 72)}
${lines.map((t, i) => `<text x="80" y="${226 + i * lead}" font-family="${SERIF}" font-size="${size}" fill="${C.text}">${esc(t)}</text>`).join('\n')}
<text x="80" y="${H - 126}" font-family="${SANS}" font-size="20" font-weight="600" letter-spacing="2" fill="${C.glass}">${esc(kicker)}</text>
${numbers.map((ln, i) => `<text x="80" y="${H - 90 + i * 32}" font-family="${SANS}" font-size="24" fill="${C.soft}">${esc(ln)}</text>`).join('\n')}
<text x="${W - 80}" y="${H - 56}" text-anchor="end" font-family="${MONO}" font-size="22" fill="${C.muted}">beyondthewindow.org</text>
</svg>
`;
}

const argv = process.argv.slice(2);
if (argv[0] !== '--posts') {
  console.error('usage: node scripts/social-image.mjs --posts [file ...]  (the site picture is drawn by scripts/preview_picture.sh)');
  process.exit(2);
}
const dir = fileURLToPath(new URL('../site/src/content/news/', import.meta.url));
const outDir = fileURLToPath(new URL('../site/public/news/', import.meta.url));
mkdirSync(outDir, { recursive: true });
const files = argv.length > 1 ? argv.slice(1).map((f) => basename(f)) : readdirSync(dir).filter((f) => f.endsWith('.md'));
for (const f of files) {
  const post = fm(readFileSync(join(dir, f), 'utf8'));
  const slug = f.replace(/\.md$/, '');
  await sharp(Buffer.from(buildPostCard(post))).png({ compressionLevel: 9 }).toFile(join(outDir, `${slug}-card.png`));
  console.log('wrote', join(outDir, `${slug}-card.png`));
}
