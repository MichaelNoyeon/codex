import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const root = path.dirname(fileURLToPath(import.meta.url));
const mode = process.argv[2] || 'check';
if (!['generate', 'check'].includes(mode)) throw new Error('Use generate or check');
if (mode === 'generate') {
  const backup = path.join(root, '.backups', new Date().toISOString().replace(/[:.]/g, '-'));
  for (const name of ['AGENTS.md', '.agents']) {
    const source = path.join(root, name);
    if (fs.existsSync(source)) {
      fs.mkdirSync(backup, { recursive: true });
      fs.cpSync(source, path.join(backup, name), { recursive: true });
    }
  }
}
const pkg = JSON.parse(fs.readFileSync(path.join(root, 'node_modules/rulesync/package.json'), 'utf8'));
const bin = typeof pkg.bin === 'string' ? pkg.bin : pkg.bin.rulesync;
for (const args of [
  ['--targets', 'codexcli,antigravity-ide', '--features', 'rules'],
  ['--targets', 'agentsskills', '--features', 'skills'],
]) {
  const result = spawnSync(process.execPath,
    [path.join(root, 'node_modules/rulesync', bin), 'generate', ...args, ...(mode === 'check' ? ['--check'] : [])],
    { cwd: root, stdio: 'inherit' });
  if (result.error) throw result.error;
  if (result.status !== 0) process.exit(result.status ?? 1);
}
