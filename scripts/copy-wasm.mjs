import fs from 'node:fs';
import path from 'node:path';

const src = path.resolve('node_modules/sql.js/dist/sql-wasm.wasm');
const dst = path.resolve('public/sql-wasm.wasm');

if (fs.existsSync(src)) {
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.copyFileSync(src, dst);
  console.log('Copied sql-wasm.wasm to public/sql-wasm.wasm');
} else {
  console.error('sql-wasm.wasm not found at', src);
  process.exit(1);
}
