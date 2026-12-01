// mermaid.parse every .mmd file and every inline ```mermaid block in the given files.
// Usage: node parse-all.mjs <file...>   (paths relative to this script's cwd)
import { JSDOM } from 'jsdom';
import { readFileSync } from 'fs';

const dom = new JSDOM('<!DOCTYPE html><body></body>');
globalThis.window = dom.window;
globalThis.document = dom.window.document;
Object.defineProperty(globalThis, 'navigator', { value: dom.window.navigator });
const createDOMPurify = (await import('dompurify')).default;
globalThis.DOMPurify = createDOMPurify(dom.window);

const mermaid = (await import('mermaid')).default;

let fail = 0;

async function check(label, src) {
  try {
    const r = await mermaid.parse(src);
    console.log(`OK   ${label} (${r.diagramType})`);
  } catch (e) {
    console.log(`FAIL ${label}: ${(e && e.message ? e.message : e).slice(0, 300)}`);
    fail = 1;
  }
}

for (const f of process.argv.slice(2)) {
  const text = readFileSync(f, 'utf8');
  if (f.endsWith('.mmd')) {
    await check(f, text);
  } else {
    const blocks = [...text.matchAll(/```mermaid\n(.*?)```/gs)];
    for (let i = 0; i < blocks.length; i++) {
      await check(`${f} mermaid-block${i}`, blocks[i][1]);
    }
  }
}
process.exit(fail);
