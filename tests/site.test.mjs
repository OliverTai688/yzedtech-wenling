// 網站的基本測試（PRD-008 §3.2）。執行：pnpm test
// 測的是正式建置後的網站；資料庫是本機的假資料庫，不連外、不碰真的資料庫。
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { after, before, describe, test } from 'node:test';
import sharp from 'sharp';
import { startFakeMongo } from './helpers/fake-mongo.mjs';
import { adminPassword, ensureBuild, linksOf, metaOf, regenerateHeaders, startSite, titleOf, unreachableDb } from './helpers/site.mjs';

const BRAND = '豐盛之翼學苑';
const BOOKING = 'https://booking.wenling.tw/activities/';
const PAGES = ['/', '/services', '/training', '/start', '/about', '/story', '/partners', '/testimonials', '/media', '/resources', '/blog', '/contact', '/legal'];

let db;
let site;

before(async () => {
  await ensureBuild();
  db = await startFakeMongo();
  // 測斷線時每次讀取只等 1 秒，不用等驅動預設的 30 秒
  site = await startSite(`${db.uri}&serverSelectionTimeoutMS=1000`);
}, { timeout: 300_000 });

after(async () => {
  await site?.close();
  await db?.close();
});

/** 讀一頁，不自動跟著轉址 */
async function visit(path, options = {}) {
  const response = await fetch(site.url + path, { redirect: 'manual', ...options });
  return { status: response.status, headers: response.headers, html: await response.text() };
}

/** 這一頁上符合條件的連結，去掉重複與 ? 後面的參數 */
const uniqueLinks = (html, prefix) => [...new Set(linksOf(html).filter((href) => href.startsWith(prefix)).map((href) => href.split('?')[0]))];

/** 404 與 500 頁不能是死路：主要內容要有回首頁和看服務的連結，頁首選單的不算 */
function assertWayOut(html, page) {
  const links = linksOf(html.slice(html.indexOf('<main'), html.indexOf('</main>')));
  assert.ok(links.some((href) => href === '/' || href.startsWith('/#')), `${page} 頁沒有回首頁的連結`);
  assert.ok(links.includes('/services'), `${page} 頁沒有看服務的連結`);
}

/** 所有服務與課程的詳細頁，從兩個總覽頁上的連結收集 */
async function detailPages() {
  const [services, training] = await Promise.all([visit('/services'), visit('/training')]);
  return [...uniqueLinks(services.html, '/services/'), ...uniqueLinks(training.html, '/training/')];
}

describe('主要頁面', () => {
  test('每一頁都打得開，標題有學苑名稱，而且不重複', async () => {
    const paths = [...PAGES, ...(await detailPages())];
    assert.ok(paths.length > PAGES.length + 10, `詳細頁只找到 ${paths.length - PAGES.length} 頁`);
    const titles = new Map();
    await Promise.all(paths.map(async (path) => {
      const { status, html } = await visit(path);
      assert.equal(status, 200, `${path} 打不開`);
      assert.match(html, /<h1\b/, `${path} 沒有大標題`);
      const title = titleOf(html);
      assert.ok(title.endsWith(`｜${BRAND}`), `${path} 的標題是「${title}」`);
      assert.equal(titles.get(title), undefined, `${path} 和 ${titles.get(title)} 的標題一樣`);
      titles.set(title, path);
    }));
  });

  test('不存在的網址回 404，而且有路可以回首頁和看服務', async () => {
    const { status, html } = await visit('/no-such-page');
    assert.equal(status, 404);
    assert.ok(titleOf(html), '404 頁沒有標題');
    assertWayOut(html, '404');
    for (const path of ['/services/no-such', '/training/no-such', '/blog/no-such']) {
      assert.equal((await visit(path)).status, 404, path);
    }
  });

  test('改過的舊網址會帶到現在的頁面', async () => {
    for (const path of ['/services/workshop', '/training/theta-basic-cert', '/faq']) {
      const { status, headers } = await visit(path);
      assert.equal(status, 308, `${path} 沒有轉址`);
      const target = new URL(headers.get('location'), site.url).pathname;
      assert.equal((await visit(target)).status, 200, `${path} 轉到的 ${target} 打不開`);
    }
  });
});

describe('預約流程', () => {
  test('首頁 → 總覽 → 詳細頁 → 預約網站，每一步都有連結可以點', async () => {
    const home = await visit('/');
    for (const list of ['/services', '/training']) {
      assert.ok(linksOf(home.html).includes(list), `首頁沒有到 ${list} 的連結`);
      const [first] = uniqueLinks((await visit(list)).html, `${list}/`);
      const detail = await visit(first);
      assert.equal(detail.status, 200, first);
      assert.ok(uniqueLinks(detail.html, BOOKING).length, `${first} 沒有預約連結`);
    }
  });

  test('每一項服務與課程都能預約；總覽和詳細頁預約的是同一項', async () => {
    const lists = await Promise.all([visit('/services'), visit('/training')]);
    const listed = lists.flatMap(({ html }) => uniqueLinks(html, BOOKING));
    const inDetails = new Set();
    for (const path of await detailPages()) {
      const { html } = await visit(path);
      const bookings = uniqueLinks(html, BOOKING);
      bookings.forEach((href) => inDetails.add(href));
      // 主題工作坊在預約網站沒有自己的一頁，改用官方 LINE 詢問
      if (path === '/training/workshop') assert.ok(uniqueLinks(html, 'https://lin.ee/').length, `${path} 沒有 LINE 連結`);
      else assert.ok(bookings.length, `${path} 沒有預約連結`);
    }
    assert.ok(listed.length > 10, `總覽只有 ${listed.length} 個預約連結`);
    for (const href of listed) assert.ok(inDetails.has(href), `總覽的 ${href} 不在任何一個詳細頁`);
  });
});

/** 一頁的轉傳預覽（PRD-008 §3.3）。三樣都要有，而且圖片要真的打得開 */
async function sharePreview(path) {
  // 用 LINE 來抓網頁時的名稱去讀，讀到的就是 LINE 看到的
  const { status, html } = await visit(path, { headers: { 'user-agent': 'facebookexternalhit/1.1;line-poker/1.0' } });
  assert.equal(status, 200, path);
  const head = html.slice(0, html.indexOf('</head>'));
  const preview = { title: metaOf(head, 'og:title'), text: metaOf(head, 'og:description'), image: metaOf(head, 'og:image') };
  for (const [name, value] of Object.entries(preview)) assert.ok(value, `${path} 的預覽沒有 ${name}`);

  // 圖片要寫完整網址；測試時換成本機的網站，不連到外面
  assert.match(preview.image, /^https:\/\//, path);
  const image = await fetch(site.url + new URL(preview.image).pathname);
  assert.equal(image.status, 200, `${path} 的圖打不開：${preview.image}`);
  assert.equal(image.headers.get('content-type'), 'image/jpeg', preview.image);
  const { format, width, height } = await sharp(Buffer.from(await image.arrayBuffer())).metadata();
  assert.deepEqual([format, width, height], ['jpeg', 1200, 630], preview.image);
  return { ...preview, pageTitle: titleOf(head) };
}

describe('轉傳預覽', () => {
  test('每一頁貼到聊天群組都有圖片、標題、一句話，而且圖片打得開', async () => {
    for (const path of [...PAGES, ...(await detailPages())]) {
      const { title, pageTitle } = await sharePreview(path);
      assert.equal(title, pageTitle, `${path} 的預覽標題不是這一頁的標題`);
    }
  });

  test('有老師照片的兩頁用自己的照片，不是全站共用的圖', async () => {
    const images = await Promise.all(['/', '/services/personal-1on1', '/training/theta-basic'].map(async (path) => (await sharePreview(path)).image));
    assert.equal(new Set(images).size, 3, images.join('\n'));
  });
});

/** 登入後台，回傳 cookie；密碼錯誤時回傳空字串 */
async function login(password) {
  const { headers } = await visit('/api/admin/login', { method: 'POST', body: JSON.stringify({ password }) });
  return headers.getSetCookie().map((cookie) => cookie.split(';')[0]).join('; ');
}

describe('後台', () => {
  const pages = ['/admin', '/admin/blog', '/admin/blog/new', `/admin/blog/${'0'.repeat(24)}`];

  test('沒有登入：每一頁都帶到登入頁，每一個 API 都拒絕', async () => {
    for (const path of pages) {
      const { status, headers } = await visit(path);
      assert.equal(status, 307, `${path} 沒有登入就打得開`);
      assert.equal(new URL(headers.get('location'), site.url).pathname, '/admin/login', `${path} 沒有帶到登入頁`);
    }
    const origin = { headers: { origin: site.url } };
    const one = `/api/admin/posts/${'0'.repeat(24)}`;
    for (const [method, path] of [['GET', '/api/admin/posts'], ['POST', '/api/admin/posts'], ['POST', '/api/admin/uploads'], ['GET', one], ['PUT', one], ['PATCH', one], ['DELETE', one]]) {
      assert.equal((await visit(path, { method, ...origin })).status, 401, `${method} ${path} 沒有登入就能用`);
    }
    const page = await visit('/admin/login');
    assert.equal(page.status, 200);
    assert.match(page.html, /type="password"/);
  });

  test('密碼錯誤或自己編的登入憑證進不去，密碼正確才進得去', async () => {
    assert.equal(await login(`${adminPassword}x`), '', '密碼錯誤卻登入成功');
    const cookie = await login(adminPassword);
    const forged = `${cookie.slice(0, -4)}AAAA`;
    assert.equal((await visit('/admin/blog', { headers: { cookie: forged } })).status, 307, '自己編的登入憑證進得去');
    const page = await visit('/admin/blog', { headers: { cookie } });
    assert.equal(page.status, 200, '密碼正確卻進不去');
    assert.match(page.html, /部落格文章/);
  });
});

describe('部落格（假資料庫）', () => {
  let cookie;
  const posts = {};
  const paragraph = (text) => ({ type: 'paragraph', content: [{ type: 'text', text }] });

  async function admin(method, path, body) {
    const response = await fetch(`${site.url}/api/admin${path}`, { method, headers: { origin: site.url, cookie }, body: body && !(body instanceof FormData) ? JSON.stringify(body) : body });
    return { status: response.status, ...(await response.json()) };
  }

  /** 資料庫斷線時做的事。做完一定恢復連線，不影響後面的測試 */
  async function whileOffline(run) {
    await db.close();
    try {
      await run();
    } finally {
      await db.open();
    }
  }

  before(async () => {
    cookie = await login(adminPassword);
    const form = new FormData();
    form.append('file', new File([fs.readFileSync(new URL('../public/images/offerings/keila-bell.webp', import.meta.url))], 'cover.webp', { type: 'image/webp' }));
    const cover = await admin('POST', '/uploads', form);
    assert.equal(cover.status, 201);
    const drafts = {
      full: { title: '測試文章一', slug: 'test-full', summary: '測試摘要', coverImageId: cover.id, status: 'published', publishedAt: '2026-01-02', content: { type: 'doc', content: [paragraph('第一段')] } },
      plain: { title: '測試文章二', slug: 'test-plain', status: 'published', publishedAt: '2026-01-01', content: { type: 'doc', content: [paragraph('沒有摘要的第一段'), paragraph('第二段')] } },
      draft: { title: '測試草稿', slug: 'test-draft', status: 'draft', content: { type: 'doc', content: [paragraph('草稿內容')] } },
    };
    for (const [name, input] of Object.entries(drafts)) {
      const created = await admin('POST', '/posts', input);
      assert.equal(created.status, 201, JSON.stringify(created));
      posts[name] = created.post;
    }
  });

  test('發布的文章在列表和文章頁都看得到，圖片打得開', async () => {
    const list = await visit('/blog');
    assert.match(list.html, /測試文章一/);
    assert.match(list.html, /測試文章二/);
    const article = await visit('/blog/test-full');
    assert.equal(article.status, 200);
    assert.equal(titleOf(article.html), `測試文章一｜${BRAND}`);
    assert.match(article.html, /第一段/);
    const image = await visit(`/api/blog/images/${posts.full.coverImageId}`);
    assert.equal(image.status, 200);
    assert.equal(image.headers.get('content-type'), 'image/webp');
  });

  test('文章的轉傳預覽：有封面和摘要就用，沒有就用全站的圖和文章第一段', async () => {
    const full = await sharePreview('/blog/test-full');
    assert.deepEqual([full.title, full.text], ['測試文章一', '測試摘要']);
    assert.ok(full.image.endsWith(`/api/blog/images/${posts.full.coverImageId}/share.jpg`), full.image);
    const plain = await sharePreview('/blog/test-plain');
    assert.deepEqual([plain.title, plain.text], ['測試文章二', '沒有摘要的第一段']);
    assert.equal(plain.image, (await sharePreview('/')).image);
    assert.equal((await visit(`/api/blog/images/${'0'.repeat(24)}/share.jpg`)).status, 404);
  });

  test('草稿不會出現在前台', async () => {
    assert.doesNotMatch((await visit('/blog')).html, /測試草稿/);
    assert.equal((await visit('/blog/test-draft')).status, 404, '知道網址就看得到草稿');
  });

  test('資料庫斷線時，原本看得到的文章和列表照樣看得到', async () => {
    const paths = ['/blog', '/blog/test-full'];
    for (const path of paths) assert.match((await visit(path)).html, /測試文章一/, path);
    await whileOffline(async () => {
      for (const path of paths) {
        await visit(path, { headers: regenerateHeaders() });
        const { status, html } = await visit(path);
        assert.equal(status, 200, `重新產生失敗後，${path} 打不開`);
        assert.match(html, /測試文章一/, `重新產生失敗後，${path} 的文章不見了`);
      }
      for (const name of ['listPublishedPosts', 'getPublishedPostBySlug']) assert.ok(site.output.text.includes(`${name} failed`), `沒有真的測到連線失敗：${name}`);
    });
  });

  test('第一次打開一篇文章時資料庫剛好斷線：先看到中文的錯誤頁，恢復後就是那篇文章', async () => {
    const created = await admin('POST', '/posts', { title: '測試文章三', slug: 'test-unseen', status: 'published', content: { type: 'doc', content: [paragraph('還沒有人看過')] } });
    posts.unseen = created.post;
    await whileOffline(async () => {
      const { status, html } = await visit('/blog/test-unseen');
      assert.equal(status, 500, '連不上時不知道有沒有這篇文章，不能說是 404');
      assert.match(html, /<html[^>]* lang="zh-Hant-TW"/, '看到的不是網站自己的錯誤頁');
      assertWayOut(html, '500');
    });
    const { status, html } = await visit('/blog/test-unseen');
    assert.equal(status, 200, '恢復連線後還是打不開');
    assert.match(html, /還沒有人看過/);
  });

  test('刪掉的文章，前台就看不到', async () => {
    for (const post of Object.values(posts)) assert.equal((await admin('DELETE', `/posts/${post.id}`)).status, 200);
    assert.equal((await visit('/blog/test-full')).status, 404);
    assert.doesNotMatch((await visit('/blog')).html, /測試文章/);
  });
});

test('資料庫連不上時，部落格和其他頁照樣打得開', async () => {
  const offline = await startSite(unreachableDb);
  try {
    const status = async (path) => (await fetch(offline.url + path)).status;
    // 每次用新的網址：問過的網址會先拿上次存下來的結果回答，就測不到連線失敗。
    // 沒有產生過的文章頁沒有內容可以給，回 500，不能當成沒有這篇文章（404）
    assert.equal(await status(`/blog/offline-${Date.now()}`), 500);
    assert.match(offline.output.text, /getPublishedPostBySlug failed/, '沒有真的測到連線失敗');
    assert.equal(await status('/blog'), 200);
    assert.equal(await status('/'), 200);
    assert.equal(await status('/services'), 200);
  } finally {
    await offline.close();
  }
});
