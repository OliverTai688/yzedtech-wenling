import Head from 'next/head';
import NotFoundPage from '../src/components/NotFoundPage';
import { pageMeta } from '../src/data';

// 伺服器出錯時的畫面，例如第一次打開某篇文章時剛好連不上資料庫（BUG-001）。
// 放在 pages/ 是因為快取頁面產生失敗時，Next.js 只認 pages/500，不會用 app/ 的 error.tsx；沒有這個檔案就是英文的預設畫面。
export default function ServerError() {
  return (
    <>
      <Head>
        <title>{pageMeta.home.title}</title>
      </Head>
      <NotFoundPage code="500" />
    </>
  );
}
