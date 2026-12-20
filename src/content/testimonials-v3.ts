// 見證（PLN-009 §3.3）：逐字抄自客戶交付的三合一圖（雲端素材庫／客戶見證圖檔／三合一圖，2026-12-20），
// 經 OCR 後對照原圖逐字核對。由設計稿 tools/data/testimonials.json 轉出。
// tier：1＝感受、老師風格；2＝關係或內在的變化；3＝具體外在結果。網頁文字卡只放第 1 級，
// 第 2、3 級只留在最後的三合一圖組裡，等客戶確認依據（PRD-006 §5 第 2 項）。
export interface Testimonial {
  /** 第幾張三合一圖（從 1 開始） */
  img: number;
  tier: 1 | 2 | 3;
  head: string;
  quote: string;
  sig: string;
  /** 對應的原始截圖檔名（不含副檔名） */
  raw?: string;
}

export const testimonialsV3: Record<string, Testimonial[]> = {
 "soul-healing": [
  {
   "img": 1,
   "tier": 1,
   "head": "我突然感覺整個人變完整了",
   "quote": "「文齡的療癒讓我感到安心……療癒後的我，和父母親的相處柔軟許多，也較能聆聽、同理他們的抱怨了。」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-01"
  },
  {
   "img": 1,
   "tier": 2,
   "head": "人家期待靈魂伴侶的出現唷",
   "quote": "「確實，我一直都有相愛不會相守的信念……還好文齡處理了，覺察到了，就做調整，人家期待靈魂伴侶的出現唷」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-02"
  },
  {
   "img": 1,
   "tier": 1,
   "head": "我有找到答案的感覺了",
   "quote": "「我允許自己可以聽不懂，也就不再怪自己，也不覺得只有自己的問題。……我有找到答案的感覺了，太好了~~非常感謝妳喔！」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-03"
  },
  {
   "img": 2,
   "tier": 1,
   "head": "讓你感受人生是有希望的",
   "quote": "「面對面療癒感覺非常安心，交給有經驗的療癒師就夠了……就是好的信念放入，讓你感受人生是有希望的」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-04"
  },
  {
   "img": 2,
   "tier": 3,
   "head": "成功結束了溝通快1年左右無結果的戀情",
   "quote": "「感謝妳的失戀療癒第二部曲：清理並結束跟前任的能量場，成功結束了溝通快1年左右無結果的戀情，各自尋求自己的幸福並祝福對方」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-05"
  },
  {
   "img": 2,
   "tier": 3,
   "head": "收到我主管有意要把我調到別組",
   "quote": "「結果我今天收到我主管有意要把我調到別組並生職的機會了……*升職……覺得很神奇」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-06"
  },
  {
   "img": 3,
   "tier": 1,
   "head": "會有一個人和我一起走了",
   "quote": "「我今天跟妳療癒的時候，有感覺到可以有一個伴侶在身邊了，下午有感覺到往後的人生不會再是一個人走，會有一個人和我一起走了」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-07"
  },
  {
   "img": 3,
   "tier": 2,
   "head": "我跟我媽的感情大躍進",
   "quote": "「幫我挖掘以及教我後來怎麼處理，我跟我媽的感情大躍進，對我媽管我的煩躁度降低超多的喔～而且今天豐盛感加倍超多的」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-08"
  },
  {
   "img": 3,
   "tier": 1,
   "head": "我知道自己有在改變",
   "quote": "「因為內在的清理，我現在再面對父母親在家的種種問題，我感到內在比較有能量去應對……雖然療癒時間有點久，但我知道自己有在改變，是慢慢的」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-09"
  },
  {
   "img": 4,
   "tier": 2,
   "head": "心中對爸爸25年的怨恨突然都鬆開了",
   "quote": "「妳這次的療癒有很大的成效了……我媽媽說她這兩天，心中對爸爸25年的怨恨突然都鬆開了」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-10"
  },
  {
   "img": 4,
   "tier": 1,
   "head": "確定了我內心真實想法是想要有伴侶的",
   "quote": "「冥想結束後，我能開始想像有另一半在我身邊，而且確定了我內心真實想法是想要有伴侶的」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-11"
  },
  {
   "img": 4,
   "tier": 2,
   "head": "就比較敢大方邀請對方體驗",
   "quote": "「隔幾天有推薦產品/服務的機會時，就比較敢大方邀請對方體驗或參與課程，覺之前得卡關的地方得到很大的疏通」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-12"
  },
  {
   "img": 5,
   "tier": 3,
   "head": "最近有遇見屬於自己的靈魂伴侶",
   "quote": "「調整多次自己的信念之後 終於不太執著交女朋友這件事……最近有遇見屬於自己的靈魂伴侶 並正在慢慢地認識中」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-13"
  },
  {
   "img": 5,
   "tier": 3,
   "head": "果真公司有加薪",
   "quote": "「在做金錢療癒之前公司有先預告在11月時會加薪，果真公司有加薪之外，公司零用金的發放也每次請款就請到」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-14"
  },
  {
   "img": 5,
   "tier": 1,
   "head": "療癒後我感覺自己的內在小孩有長大",
   "quote": "「療癒後我感覺自己的內在小孩有長大，比較可以面對……我可以覺察到自己內心發抖的感覺不見了」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-15"
  },
  {
   "img": 6,
   "tier": 3,
   "head": "過了不久就交到新的男友",
   "quote": "「謝謝老師，上次上完您的課程後，過了不久就交到新的男友，男友還幫我發現到工作上的問題，讓我能在困難中求得突破」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-16"
  },
  {
   "img": 6,
   "tier": 2,
   "head": "至少和好化解一下之前大吵的關係",
   "quote": "「應該是我近期做希塔最放鬆最進入狀況的一次！……算是至少和好化解一下之前大吵的關係」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-18"
  },
  {
   "img": 6,
   "tier": 1,
   "head": "你的希塔療癒很不一樣",
   "quote": "「你的希塔療癒很不一樣……一直引導正面思考，這件事情帶來的正面意義，而不是告訴當事人怎麼做才是對的」",
   "sig": "心靈引渡人 個案回饋",
   "raw": "raw-soul-healing-19"
  }
 ],
 "basicdna": [
  {
   "img": 1,
   "tier": 1,
   "head": "相信自己值得更多好運",
   "quote": "「內心深處的信念有明顯的轉變，讓我變得開始能相信自己值得更多好運與期待更好的未來。……讓我在很短的時間內就感受到希塔的魅力。」",
   "sig": "希塔療癒基礎班 學員回饋",
   "raw": "raw-basicdna-01"
  },
  {
   "img": 1,
   "tier": 1,
   "head": "理性、感性兼具的療癒師",
   "quote": "「我感覺文齡是理性、感性兼具的療癒師，會理性分析，也很有愛，常會是用支持的方式去引導或接住我的自我貶值感」",
   "sig": "希塔療癒基礎班 學員回饋",
   "raw": "raw-basicdna-02"
  },
  {
   "img": 1,
   "tier": 3,
   "head": "昨天半夜就有人來問包班",
   "quote": "「我星期日上課的時候許願11月至少成功開三班手作班，昨天半夜就有人來問包班～而且是陌生客人，真的好開心哦」",
   "sig": "希塔療癒基礎班 學員回饋",
   "raw": "raw-basicdna-03"
  },
  {
   "img": 2,
   "tier": 2,
   "head": "我的人生因為妳，而有很大的飛躍",
   "quote": "「感謝文齡，妳是我生命的貴人……我的人生因為妳，而有很大的飛躍。……那些阻礙我豐盛的恐懼消失了，計畫邀約越來越多」",
   "sig": "豐盛奇蹟30天 學員回饋",
   "raw": "raw-basicdna-17"
  },
  {
   "img": 2,
   "tier": 1,
   "head": "很確定自己走在正確的道路上",
   "quote": "「今天起床之後有一種第一次很確定自己走在正確的道路上，很踏實的感覺，以前從來沒有過」",
   "sig": "豐盛奇蹟 公益直播回饋",
   "raw": "raw-basicdna-18"
  },
  {
   "img": 2,
   "tier": 1,
   "head": "相信自己會越來越富足幸福",
   "quote": "「今天讓我感受到滿滿的祝福與幸福能量，相信自己是值得擁有金錢的幸福，相信自己會越來越富足幸福」",
   "sig": "豐盛奇蹟 公益直播回饋",
   "raw": "raw-basicdna-19"
  },
  {
   "img": 2,
   "tier": 1,
   "head": "自己對錢不再有負面的信念",
   "quote": "「自己對錢不再有負面的信念，而是跟金錢有良好關係，可以用金錢創造我想要的人生」",
   "sig": "豐盛奇蹟 公益直播回饋",
   "raw": "raw-basicdna-20"
  }
 ]
};

/** 客戶交付說明指定的標示（客戶見證圖檔／說明.txt） */
export const testimonialDisclaimer = '個人經驗分享，感受因人而異';

/** 圖檔尺寸（public/images/offerings/*.webp），給 width／height 用，避免版面跳動 */
export const imageSizes: Record<string, [number, number]> = {"book-7weeks": [429, 580], "book-goodwoman": [600, 807], "cert-theta-1-m": [600, 849], "cert-theta-1": [1400, 1981], "cert-theta-2-m": [600, 849], "cert-theta-2": [1400, 1981], "cert-theta-3-m": [600, 849], "cert-theta-3": [1400, 1981], "cert-theta-4-m": [600, 849], "cert-theta-4": [1400, 1981], "cert-theta-5-m": [600, 849], "cert-theta-5": [1400, 1981], "cert-thp-1-m": [600, 424], "cert-thp-1": [1400, 989], "cert-thp-2-m": [600, 424], "cert-thp-2": [1400, 989], "cert-thp-3-m": [600, 424], "cert-thp-3": [1400, 989], "keila-bell": [1400, 933], "keila-offer-a": [900, 1125], "keila-offer-c": [1400, 933], "keila-offer-d": [900, 1125], "proof-basicdna-01-m": [640, 1465], "proof-basicdna-01": [1080, 2472], "proof-basicdna-02-m": [640, 1755], "proof-basicdna-02": [1080, 2962], "proof-soul-healing-01-m": [640, 1521], "proof-soul-healing-01": [1080, 2567], "proof-soul-healing-02-m": [640, 1190], "proof-soul-healing-02": [1080, 2008], "proof-soul-healing-03-m": [640, 1158], "proof-soul-healing-03": [1080, 1954], "proof-soul-healing-04-m": [640, 1418], "proof-soul-healing-04": [1080, 2393], "proof-soul-healing-05-m": [640, 1596], "proof-soul-healing-05": [1080, 2694], "proof-soul-healing-06-m": [640, 1374], "proof-soul-healing-06": [1080, 2319], "raw-basicdna-01-t": [82, 160], "raw-basicdna-01": [1000, 1951], "raw-basicdna-02-t": [138, 160], "raw-basicdna-02": [1000, 1154], "raw-basicdna-03-t": [90, 160], "raw-basicdna-03": [1000, 1778], "raw-basicdna-17-t": [60, 160], "raw-basicdna-17": [1000, 2655], "raw-basicdna-18-t": [123, 160], "raw-basicdna-18": [1000, 1302], "raw-basicdna-19-t": [222, 160], "raw-basicdna-19": [1000, 719], "raw-basicdna-20-t": [101, 160], "raw-basicdna-20": [1000, 1582], "raw-soul-healing-01-t": [91, 160], "raw-soul-healing-01": [804, 1414], "raw-soul-healing-02-t": [92, 160], "raw-soul-healing-02": [640, 1108], "raw-soul-healing-03-t": [101, 160], "raw-soul-healing-03": [782, 1236], "raw-soul-healing-04-t": [122, 160], "raw-soul-healing-04": [830, 1084], "raw-soul-healing-05-t": [211, 160], "raw-soul-healing-05": [678, 514], "raw-soul-healing-06-t": [124, 160], "raw-soul-healing-06": [536, 692], "raw-soul-healing-07-t": [162, 160], "raw-soul-healing-07": [618, 608], "raw-soul-healing-08-t": [152, 160], "raw-soul-healing-08": [590, 618], "raw-soul-healing-09-t": [113, 160], "raw-soul-healing-09": [638, 904], "raw-soul-healing-10-t": [90, 160], "raw-soul-healing-10": [850, 1504], "raw-soul-healing-11-t": [89, 160], "raw-soul-healing-11": [830, 1486], "raw-soul-healing-12-t": [155, 160], "raw-soul-healing-12": [644, 662], "raw-soul-healing-13-t": [95, 160], "raw-soul-healing-13": [768, 1286], "raw-soul-healing-14-t": [82, 160], "raw-soul-healing-14": [604, 1178], "raw-soul-healing-15-t": [88, 160], "raw-soul-healing-15": [724, 1314], "raw-soul-healing-16-t": [194, 160], "raw-soul-healing-16": [802, 662], "raw-soul-healing-18-t": [89, 160], "raw-soul-healing-18": [728, 1308], "raw-soul-healing-19-t": [101, 160], "raw-soul-healing-19": [630, 994]};
