import { toShareJpeg } from '../../../../../../lib/blog/compress';
import { GET as getImage } from '../route';

// 部落格圖片的轉傳預覽版（PRD-008 §3.3）：同一張圖裁成 1200×630 的 JPEG。資料庫存的是 WebP，
// 不是每個聊天軟體都看得懂。找圖、找不到時的回應、快取時間都沿用原圖的輸出（../route.ts）。
export const runtime = 'nodejs';

export async function GET(request: Request, context: { params: Promise<{ id: string }> }) {
  // 不帶原本的請求標頭：避免因為對方存過原圖而拿到沒有內容的 304
  const original = await getImage(new Request(request.url), context);
  if (!original.ok) return original;

  const headers = new Headers(original.headers);
  headers.set('Content-Type', 'image/jpeg');
  headers.delete('Content-Length');
  headers.delete('ETag');
  return new Response(await toShareJpeg(Buffer.from(await original.arrayBuffer())), { headers });
}
