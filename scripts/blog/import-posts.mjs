#!/usr/bin/env node
// 把 scripts/blog/b01-b03.json 的文章經後台 API 發布到指定網站（走和後台編輯器一樣的驗證與 HTML 產生）。
//
//   node scripts/blog/import-posts.mjs https://網站網址
//
// 會詢問後台密碼（輸入時不顯示），也可以先設環境變數 ADMIN_PASSWORD。
// 已經有同樣網址代稱（slug）的文章會略過，重跑不會重複發文。
import { readFile } from 'node:fs/promises';
import { createInterface } from 'node:readline';

const base = (process.argv[2] ?? '').replace(/\/+$/, '');
if (!/^https?:\/\//.test(base)) {
  console.error('用法：node scripts/blog/import-posts.mjs https://網站網址');
  process.exit(1);
}

function askHidden(question) {
  return new Promise((resolve) => {
    const rl = createInterface({ input: process.stdin, output: process.stdout, terminal: true });
    rl._writeToOutput = (s) => { if (s.includes(question)) process.stdout.write(s); };
    rl.question(question, (answer) => { rl.close(); process.stdout.write('\n'); resolve(answer); });
  });
}

const password = process.env.ADMIN_PASSWORD || (await askHidden('後台密碼：'));
const headers = { 'content-type': 'application/json', origin: base };

const login = await fetch(`${base}/api/admin/login`, { method: 'POST', headers, body: JSON.stringify({ password }) });
if (!login.ok) {
  console.error('登入失敗：', login.status, (await login.json().catch(() => ({}))).error ?? '');
  process.exit(1);
}
const cookie = login.headers.getSetCookie().map((c) => c.split(';')[0]).join('; ');

const listed = await fetch(`${base}/api/admin/posts`, { headers: { cookie } });
if (!listed.ok) {
  console.error('讀取文章列表失敗：', listed.status);
  process.exit(1);
}
const existing = new Set((await listed.json()).posts.map((p) => p.slug));

const posts = JSON.parse(await readFile(new URL('./b01-b03.json', import.meta.url), 'utf8'));
let failed = 0;
// 倒序送出：列表依發布時間新到舊排，B01 會在最上面
for (const { code, ...post } of [...posts].reverse()) {
  if (existing.has(post.slug)) {
    console.log(`${code} 已存在，略過：${base}/blog/${post.slug}`);
    continue;
  }
  const res = await fetch(`${base}/api/admin/posts`, { method: 'POST', headers: { ...headers, cookie }, body: JSON.stringify(post) });
  const body = await res.json().catch(() => ({}));
  if (res.ok) {
    console.log(`${code} 已發布：${base}/blog/${body.post.slug}`);
  } else {
    failed += 1;
    console.error(`${code} 失敗：`, res.status, body.error ?? '');
  }
}
process.exit(failed ? 1 : 0);
