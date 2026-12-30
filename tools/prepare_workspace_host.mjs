// Build the unmodified desktop Host entry against the pinned public packages.
// Run this in a new directory. No installer, patching or lifecycle scripts.
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {createRequire} from 'node:module'
import {copyFileSync, mkdirSync, readFileSync, writeFileSync} from 'node:fs'
import {join, resolve} from 'node:path'
import assert from 'node:assert/strict'

const [checkout, destination] = process.argv.slice(2)
if (!checkout || !destination) throw Error('Expected an upstream checkout and new output directory')
const source = resolve(checkout)
const root = resolve(destination)
const deps = join(import.meta.dirname, 'desktop-host')
const record = JSON.parse(readFileSync(join(import.meta.dirname, '../workspace/desktop-parent/upstream.json')))
const git = (...args) => execFileSync('git', ['-C', source, ...args])
const version = record.hostVersion
const read = name => git('show', record.commit + ':' + name)
const sha = bytes => createHash('sha256').update(bytes).digest('hex')
const raw = read('apps/desktop-host/package.json')
assert.equal(sha(raw), record.sources['apps/desktop-host/package.json'])
assert.equal(JSON.parse(raw).version, version)
const mod = createRequire(join(source, 'package.json'))
const ts = mod('typescript')
assert.equal('TypeScript ' + ts.version, record.compiler)
const lock = JSON.parse(readFileSync(join(deps, 'package-lock.json')))
for (const [name, entry] of Object.entries(lock.packages)) {
  if (!name) continue
  assert.ok(entry.resolved.startsWith('https://registry.npmjs.org/') && entry.integrity)
  if (name.includes('/@deepseek-ai/dsh')) assert.equal(entry.version, version)
}
const compiled = new Map()
const prefix = 'apps/desktop-host/src/'
for (const file of git('ls-tree','-r','--name-only',record.commit,'--',prefix).toString().trim().split('\n')) {
  const name = file.slice(prefix.length)
  assert.match(name, /^[a-z-]+\.ts$/)
  const result = ts.transpileModule(read(file).toString(), {fileName:file,reportDiagnostics:true,
    compilerOptions:{module:ts.ModuleKind.ESNext,target:ts.ScriptTarget.ES2024,rewriteRelativeImportExtensions:true}})
  assert.equal(result.diagnostics.length, 0)
  compiled.set('lib/' + name.slice(0, -3) + '.js', Buffer.from(result.outputText))
}
assert.ok(compiled.has('lib/index.js'))
compiled.set('package.json', raw)
compiled.set('cordis.patch.yml', read('apps/desktop-host/cordis.patch.yml'))
for (const name of ['LICENSE','THIRD_PARTY_NOTICES.md']) compiled.set(name,read(name))
mkdirSync(root, {mode:0o700})
const runtime = join(root, 'dsh')
mkdirSync(runtime)
for (const name of ['package.json','package-lock.json']) copyFileSync(join(deps,name),join(runtime,name))
execFileSync('npm',['ci','--ignore-scripts','--no-audit','--no-fund'],{cwd:runtime,stdio:'inherit'})
const host = join(runtime,'node_modules/@deepseek-ai/dsh-desktop-host')
mkdirSync(host)
mkdirSync(join(host, 'lib'))
const generated = {}
for (const [name, bytes] of compiled) {
  writeFileSync(join(host,name), bytes, {flag:'wx'})
  generated[name] = sha(bytes)
}
writeFileSync(join(root,'desktop-host.json'),JSON.stringify({commit:record.commit,version,generated},null,2)+'\n')
console.log('Prepared original desktop Host', version, record.commit)
