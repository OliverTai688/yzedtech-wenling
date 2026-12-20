// 提案 E 購買框的金額計算（PLN-009 §3.1）。四捨五入到整數元；進位方式待客戶確認（PRD-006 §5 第 3 項）。

export const formatNT = (v: number) => `NT$ ${Math.round(v).toLocaleString('en-US')}`;

/** 服務：單價 × 次數 × 折數。was 是未折扣的小計（有折扣時顯示刪除線）。 */
export function servicePrice(unit: number, times: number, factor: number) {
  const now = Math.round(unit * times * factor);
  return { now, was: factor < 1 ? unit * times : null };
}

/** 課程：合報現折只適用基礎班（文案集費用表）；其他報名類型不疊加。 */
export function coursePrice(price: number, people: number, offPerPerson: number, isBase: boolean) {
  const n = isBase ? people : 1;
  const d = isBase ? offPerPerson : 0;
  return { now: (price - d) * n, was: d ? price * n : null, people: n };
}
