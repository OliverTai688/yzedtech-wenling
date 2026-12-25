// 測試用：啟動正式建置後的網站（和訪客看到的是同一份），並提供讀網頁的小工具（PRD-008 §3.2）。
import { spawn } from 'node:child_process';
import { randomBytes } from 'node:crypto';
import { once } from 'node:events';
import fs from 'node:fs';
import net from 'node:net';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const nextBin = path.join(root, 'node_modules/next/dist/bin/next');

/** 只在這一次測試有效的後台密碼，每次隨機產生 */
export const adminPassword = randomBytes(18).toString('base64url');

// 網站會讀的設定全部在這裡指定，連沒用到的也給空值：Next.js 不會用 .env.local 覆寫已經存在的環境變數，
// 所以開發者電腦上的 .env.local（可能是真的資料庫）不會被測試用到。
function testEnv(mongoUri) {
  return {
    ...process.env,
    NODE_ENV: 'production',
    NEXT_TELEMETRY_DISABLED: '1',
    MONGODB_URI: mongoUri,
    MONGODB_DB: 'test',
    ADMIN_PASSWORD: adminPassword,
    ADMIN_SESSION_SECRET: randomBytes(32).toString('base64url'),
  };
}

function runNext(args, mongoUri) {
  const child = spawn(process.execPath, [nextBin, ...args], { cwd: root, env: testEnv(mongoUri), stdio: ['ignore', 'pipe', 'pipe'] });
  const output = { text: '' };
  for (const stream of [child.stdout, child.stderr]) stream.on('data', (chunk) => (output.text += chunk));
  return { child, output };
}

const SOURCES = ['app', 'components', 'lib', 'pages', 'public', 'src', 'middleware.ts', 'next.config.js', 'package.json', 'pnpm-lock.yaml', 'postcss.config.mjs', 'tsconfig.json'];

function lastModified(file) {
  const stat = fs.statSync(file);
  if (!stat.isDirectory()) return stat.mtimeMs;
  return Math.max(stat.mtimeMs, ...fs.readdirSync(file).map((name) => lastModified(path.join(file, name))));
}

/** 連不上的資料庫：埠 1 沒有任何服務。只等 0.3 秒，不用等驅動預設的 30 秒 */
export const unreachableDb = 'mongodb://127.0.0.1:1/?serverSelectionTimeoutMS=300';

/** 沒有建置過，或程式比上次建置新，就先建置。故意給一個連不上的資料庫：這時建置也要成功（BUG-001） */
export async function ensureBuild() {
  const built = fs.statSync(path.join(root, '.next/BUILD_ID'), { throwIfNoEntry: false })?.mtimeMs ?? 0;
  if (built > Math.max(...SOURCES.map((name) => lastModified(path.join(root, name))))) return;
  const { child, output } = runNext(['build'], unreachableDb);
  const [code] = await once(child, 'exit');
  if (code !== 0) throw new Error(`建置失敗：\n${output.text}`);
}

async function freePort() {
  const server = net.createServer().listen(0, '127.0.0.1');
  await once(server, 'listening');
  const { port } = server.address();
  server.close();
  await once(server, 'close');
  return port;
}

/** 在隨機的埠啟動網站。url 是網址，output.text 是伺服器印出的訊息，用完要 close() */
export async function startSite(mongoUri) {
  const port = await freePort();
  const { child, output } = runNext(['start', '-H', '127.0.0.1', '-p', String(port)], mongoUri);
  const url = `http://127.0.0.1:${port}`;
  const close = async () => {
    if (child.exitCode !== null || child.signalCode !== null) return;
    child.kill();
    await once(child, 'exit');
  };
  for (let i = 0; i < 150; i += 1) {
    if (child.exitCode !== null) break;
    if (await fetch(`${url}/favicon.ico`).then((response) => response.ok, () => false)) return { url, output, close };
    await new Promise((resolve) => setTimeout(resolve, 200));
  }
  await close();
  throw new Error(`網站沒有啟動：\n${output.text}`);
}

/**
 * 讀一頁時帶上這個標頭，網站會馬上重新產生它，等產生完才回應，不必等 5 分鐘的更新時間。
 * Next.js 自己的 res.revalidate() 也是這樣做；權杖每次建置都不同，要從建置結果裡讀。
 */
export function regenerateHeaders() {
  const { preview } = JSON.parse(fs.readFileSync(path.join(root, '.next/prerender-manifest.json'), 'utf8'));
  return { 'x-prerender-revalidate': preview.previewModeId };
}

// ── 讀網頁 ──────────────────────────────────────────────────────────────

const ENTITIES = { '&amp;': '&', '&quot;': '"', '&#x27;': "'", '&lt;': '<', '&gt;': '>' };
const decode = (text) => text.replace(/&(?:amp|quot|#x27|lt|gt);/g, (entity) => ENTITIES[entity]);
const attribute = (tag, name) => decode(tag.match(new RegExp(`\\s${name}="([^"]*)"`))?.[1] ?? '');
const tags = (html, name) => html.match(new RegExp(`<${name}\\b[^>]*>`, 'g')) ?? [];

export const titleOf = (html) => decode(html.match(/<title>([^<]*)<\/title>/)?.[1] ?? '');
/** 頁面上所有連結的網址 */
export const linksOf = (html) => tags(html, 'a').map((tag) => attribute(tag, 'href'));
/** <meta name 或 property="key"> 的內容，沒有就是空字串 */
export function metaOf(html, key) {
  const tag = tags(html, 'meta').find((item) => attribute(item, 'property') === key || attribute(item, 'name') === key);
  return tag ? attribute(tag, 'content') : '';
}
