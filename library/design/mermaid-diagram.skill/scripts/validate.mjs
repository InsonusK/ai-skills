#!/usr/bin/env node
// Source: skill mermaid-diagram. Run with Node >=24 after npm ci beside this file.
import {readFileSync, readdirSync, statSync, realpathSync} from 'node:fs';
import path from 'node:path';
import {parse as parseYaml} from 'yaml';
import {JSDOM} from 'jsdom';

const dom = new JSDOM('<!DOCTYPE html><body></body>');
globalThis.window = dom.window;
globalThis.document = dom.window.document;
globalThis.Option = dom.window.Option;
Object.defineProperty(globalThis, 'navigator', {value: dom.window.navigator, configurable: true});
const createDOMPurify = (await import('dompurify')).default;
globalThis.DOMPurify = createDOMPurify(dom.window);
const mermaid = (await import('mermaid')).default;
mermaid.initialize({startOnLoad: false});

let errors = 0, diagrams = 0;
const seen = new Set();
function fail(label, message) { errors++; console.error(`FAIL ${label}: ${message}`); }
const options = process.argv.slice(2);
let root = process.cwd();
if (options[0] === '--root') { options.shift(); root = path.resolve(options.shift() ?? ''); }
if (!options.length || options.some(x => x.startsWith('--'))) {
  console.error('Usage: node validate.mjs [--root DIR] FILE_OR_DIRECTORY... (.md, .mmd)');
  process.exit(2);
}
function sources(target) {
  const stat = statSync(target);
  if (stat.isDirectory()) return readdirSync(target, {withFileTypes: true})
    .filter(x => !x.isSymbolicLink() && !['node_modules', '.git'].includes(x.name) && (x.isDirectory() || /\.(md|mmd)$/.test(x.name)))
    .flatMap(x => sources(path.join(target, x.name)));
  if (!target.endsWith('.md') && !target.endsWith('.mmd')) throw Error(`unsupported input ${target}`);
  return [target];
}
// Markdown fences are parsed before imports, so illustrative @imports are never embeds.
export function blocks(text) {
  const lines = text.split(/\r?\n/), out = [], prose = [];
  let fence = null, body = [], start = 0, language = '';
  lines.forEach((line, index) => {
    if (!fence) {
      const open = line.match(/^\s{0,3}(`{3,}|~{3,})([^`]*)$/);
      if (open) { fence = open[1]; language = open[2].trim().split(/\s+/)[0]; start = index + 2; body = []; }
      else prose.push([index + 1, line]);
    } else if (new RegExp(`^\\s{0,3}${fence[0]}{${fence.length},}\\s*$`).test(line)) {
      out.push({language, body: body.join('\n'), line: start}); fence = null;
    } else body.push(line);
  });
  if (fence) throw Error(`unclosed Markdown fence at line ${start - 1}`);
  return {out, prose};
}
async function diagram(file, source, line, inline) {
  // Mermaid frontmatter extraction requires LF, including on Windows checkouts.
  source = source.replace(/\r\n?/g, '\n');
  const label = `${file}:${line}`;
  diagrams++;
  try {
    await mermaid.parse(source);
    const parsed = await mermaid.mermaidAPI.getDiagramFromText(source);
    const db = parsed.db;
    let count;
    if (parsed.type === 'treeView') {
      // Mermaid exposes the parsed effective configuration; require explicit frontmatter too.
      const frontmatter = source.match(/^---\s*\n([\s\S]*?)\n---\s*\n/);
      const cfg = frontmatter ? parseYaml(frontmatter[1])?.config ?? {} : {};
      if (!/^---\s*\n[\s\S]*?\n---\s*\n/.test(source) ||
          cfg.treeView?.showIcons !== true || cfg.themeVariables?.treeView?.labelColor !== '#888' ||
          cfg.themeVariables?.treeView?.lineColor !== '#999') {
        fail(label, 'treeView requires frontmatter config: showIcons true, labelColor #888, lineColor #999');
      }
      count = db.getCount() - 1; // Mermaid includes a synthetic root, not a diagram entry.
    } else if (parsed.type === 'sequence') {
      count = db.getActors().size;
      const messages = db.getMessages();
      const signals = messages.filter(x => x.from && x.to && x.type !== db.LINETYPE.NOTE);
      if (!messages.some(x => x.type === db.LINETYPE.AUTONUMBER) &&
          !signals.every(x => /^\d+[.)]\s/.test(x.message))) fail(label, 'sequence steps need autonumber or explicit numbered messages');
      if (!messages.some(x => x.type === db.LINETYPE.ACTIVE_START)) fail(label, 'sequence needs lifeline activation');
      if (!messages.some(x => x.type === db.LINETYPE.ACTIVE_END)) fail(label, 'sequence needs lifeline deactivation');
    } else if (typeof db.getVertices === 'function') count = db.getVertices().size;
    else if (inline) fail(label, `inline size counting unsupported for ${parsed.type}; extract to diagrams/*.mmd for explicit placement`);
    if (!inline && count > (parsed.type === 'sequence' ? 3 : 5) && path.basename(path.dirname(file)) !== 'diagrams') fail(label, 'large standalone diagram must live under diagrams/');
    if (inline && count > (parsed.type === 'sequence' ? 3 : 5)) fail(label, `large inline ${parsed.type}: ${count} elements; extract to diagrams/*.mmd and @import`);
  } catch (error) { fail(label, String(error.message ?? error).slice(0, 900)); }
}
async function markdown(file) {
  const {out, prose} = blocks(readFileSync(file, 'utf8'));
  for (const block of out) {
    if (block.language === 'mermaid') await diagram(file, block.body, block.line, true);
    else if (['', 'text', 'txt', 'plaintext'].includes(block.language)) {
      const lines = block.body.split('\n');
      if (!/[→►▲▼]/.test(block.body) && (/[├└]──/.test(block.body) || lines.filter(x => /^\s{2,}[\w{}.@-]+(?:\/|\.\w+)(?:\s+#.*)?$/.test(x)).length >= 4))
        fail(`${file}:${block.line}`, 'possible plain-text directory tree; use treeView or clarify non-directory illustration');
    }
  }
  for (const [line, text] of prose) {
    const embed = text.match(/^\s*@import\s+["']([^"']+)["']\s*\{\s*as\s*=\s*["']mermaid["']\s*\}\s*$/);
    if (!embed) continue;
    const target = path.resolve(path.dirname(file), embed[1]);
    if (!target.endsWith('.mmd') || !statSync(target).isFile()) throw Error(`${file}:${line}: missing/unsupported import ${embed[1]}`);
    if (path.dirname(target) !== path.join(path.dirname(file), 'diagrams')) fail(`${file}:${line}`, 'embedded diagram must live in a diagrams folder beside its Markdown owner');
    await validate(target);
  }
}
async function validate(file) {
  file = realpathSync(file);
  if (seen.has(file)) return;
  seen.add(file);
  try {
    if (file.endsWith('.mmd')) await diagram(file, readFileSync(file, 'utf8'), 1, false);
    else await markdown(file);
  } catch (error) { fail(file, error.message ?? error); }
}
for (const input of options) {
  try { for (const file of sources(path.resolve(root, input))) await validate(file); }
  catch (error) { fail(input, error.message ?? error); }
}
console.log(`Mermaid: ${diagrams} diagram(s), ${seen.size} file(s), ${errors} failure(s).`);
console.log('Manual: graphical MPE preview, architecture correctness, real project correspondence, emphasis/comment meaning; activation coverage per branch and size semantics for standalone uncommon diagram types.');
process.exitCode = errors ? 1 : 0;
