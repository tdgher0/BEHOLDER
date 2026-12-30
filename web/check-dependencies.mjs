// Read-only dependency check; npm ci remains the installation method.
import { existsSync, readFileSync } from 'node:fs'
import { spawnSync } from 'node:child_process'

const readJson = (path) => JSON.parse(readFileSync(new URL(path, import.meta.url), 'utf8'))
const manifest = readJson('./package.json')
const lock = readJson('./package-lock.json')
const expectedNode = readFileSync(new URL('./.node-version', import.meta.url), 'utf8').trim()
const errors = []
if (![expectedNode, '26'].includes(process.versions.node.split('.')[0])) {
  errors.push(`Node ${expectedNode} or 26 required; found ${process.versions.node}`)
}
for (const group of ['dependencies', 'devDependencies']) {
  const declared = manifest[group] ?? {}
  const locked = lock.packages[''][group] ?? {}
  if (Object.keys(declared).length !== Object.keys(locked).length) {
    errors.push(`${group}: manifest and lockfile differ`)
  }
  for (const [name, version] of Object.entries(declared)) {
    if (!/^\d+\.\d+\.\d+(?:-[\w.-]+)?$/.test(version) || locked[name] !== version) {
      errors.push(`${name}: direct dependency must match an exact lockfile pin`)
    }
  }
}
for (const [path, record] of Object.entries(lock.packages)) {
  if (!path) continue
  const location = new URL(`./${path}/package.json`, import.meta.url)
  if (existsSync(location) && readJson(location).version !== record.version) {
    errors.push(`${path}: installed version differs from lockfile`)
  }
}
if (!process.env.npm_execpath) errors.push('Run using npm run verify:deps')
if (errors.length) {
  console.error(errors.join('\n'))
  process.exit(1)
}
const tree = spawnSync(process.execPath, [process.env.npm_execpath, 'ls', '--all', '--json'],
  { cwd: new URL('./', import.meta.url), encoding: 'utf8', maxBuffer: 4 * 1024 * 1024 })
if (tree.error || tree.status !== 0) {
  console.error(tree.error?.message ?? tree.stderr ?? tree.stdout)
  process.exit(1)
}
console.log(`PASS: Node ${process.versions.node}; lockfile pins and installed npm dependency tree verified.`)

