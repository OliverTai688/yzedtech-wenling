# 產生 acc1.json：提案 E 兩頁試行 驗收報告（ACC-009、PRD-006）
import json, pathlib, subprocess
A = pathlib.Path('/private/tmp/claude-501/s/012959542033/scratchpad/acc')
OUT = pathlib.Path(__file__).parent
R = json.load(open(A / 'summary.json'))
B = []
def h1(t, br=True): B.append({'t': 'h1', 'text': t, 'br': br})
def h2(t): B.append({'t': 'h2', 'text': t})
def h3(t): B.append({'t': 'h3', 'text': t})
def p(t): B.append({'t': 'p', 'text': t})
def note(t): B.append({'t': 'note', 'text': t})
def ul(*items): B.append({'t': 'ul', 'items': list(items)})
def tbl(rows, widths, header=True):
    if B and B[-1]['t'] in ('h1', 'h2', 'h3'): B.append({'t': 'p', 'text': '　'})
    B.append({'t': 'table', 'rows': rows, 'widths': widths, 'header': header})
def img(path, caption=None, maxw=930, maxh=520, label=None):
    f = A / path
    out = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(f)], capture_output=True, text=True).stdout
    w = int(out.split('pixelWidth:')[1].split()[0]); h = int(out.split('pixelHeight:')[1].split()[0])
    k = min(maxw / w, maxh / h)
    B.append({'t': 'img', 'path': str(f), 'w': round(w * k), 'h': round(h * k), 'label': label, 'caption': caption})

OK = '✅ 通過'
s, c = R['service-1440'], R['course-1440']
B.append({'t': 'title', 'sub': '豐盛之翼學苑官網｜提案 E 兩頁試行 驗收報告（ACC-009）', 'text': '設計稿第十八版做成正式站：心靈引渡人、希塔基礎 DNA、服務總覽、課程總覽'})
tbl([['項目', '內容'],
     ['日期', '2026-12-20'],
     ['範圍', '/services/personal-1on1、/training/theta-basic、/services、/training（PRD-006）。其他 12 個詳細頁維持現行版面。'],
     ['驗收環境', '本機正式建置（pnpm build ＋ next start），無頭 Chrome；桌機 1440×900、手機 390×844。設計稿用同一套腳本量測作為對照。'],
     ['分支', 'claude/proposal-e-v18（尚未推送、尚未部署）'],
     ['結論', 'PRD-006 的 9 個目標，自動檢查全部通過。上線還要等客戶回答 8 個問題（第 5 節），以及實機與慢速網路測試（第 4 節）。']], [1.6, 8])
B.append({'t': 'toc'})

h1('1. 目標與評估框架', br=False)
p('目標與通過標準定在 PRD-006 §3，開發前就寫好，驗收照它逐項檢查。')
tbl([['目標', '通過標準', '結果'],
     ['G1 和設計稿一致', '結構清單（購買框、信任列、章節、見證卡、FAQ、收合區、方案、次數、圖組、燈箱、購買列）與設計稿相同；並排截圖沒有缺漏', OK + '（8 組頁面×尺寸全部相同）'],
     ['G2 第一屏完成選擇', '桌機價格與按鈕 < 1 屏；手機底部購買列載入時可見', OK + f'（服務 {s["first"]["price"]} 屏、課程 {c["first"]["price"]} 屏；手機購買列可見）'],
     ['G3 金額正確', '所有組合等於算式', OK + f'（{R["_prices"]["n"]} 組，購買框、頂部列、手機列三處一致）'],
     ['G4 文字逐字', '可見文字都比對得到來源', OK + f'（{R["_text"]["n"]} 段；9 段是原文的組合，見 2.4）'],
     ['G5 專業不過頭', '見證卡只放第 1 級；有免責字；減少動態時沒有動畫', OK],
     ['G6 可及性', '方案可用鍵盤；燈箱可用鍵盤切換；圖片有替代文字；手機沒有橫向捲動', OK],
     ['G7 效能', '第一屏照片 1 張；LCP < 2.5 秒；沒有 JavaScript 也有內容', OK + '（本機量測，見 2.7 的限制）'],
     ['G8 不影響其他頁', '17 個路由 200；lint、build、content:check 通過', OK],
     ['G9 量得到', 'booking_click 帶 offering、plan、qty、位置', OK]], [2.2, 4.6, 2.8])

h1('2. 結果明細')
h2('2.1 G1：和設計稿一致')
rows = [['頁面', '尺寸', '章節', '見證卡', 'FAQ', '收合區', '方案／次數', '圖組', '結構相同']]
for k, nm in [('service', '心靈引渡人'), ('course', '希塔基礎 DNA'), ('services', '服務總覽'), ('training', '課程總覽')]:
    for w in (1440, 390):
        x = R[f'{k}-{w}']; st = x['struct']
        rows.append([nm, '桌機' if w == 1440 else '手機', str(st['ch']), str(st['cards']), str(st['qa']), str(st['mfold']), f"{st['opts']}／{st['qty']}" if st['opts'] else (f"卡片 {st['tiles']}" if st['tiles'] else '—'), str(st['wall']), '✅' if x['struct_eq'] else '❌'])
tbl(rows, [1.6, 0.7, 0.7, 0.8, 0.7, 0.8, 1.4, 0.7, 1])
p('下面的截圖左邊是設計稿第十八版，右邊是正式站（本機建置）。差別只有：正式站用網站本身的頁首、頁尾；設計稿上的藍色編號是設計註記，不是網站內容；總覽頁下方保留網站原有的「下一步」與行動區塊。')
for i in range(3): img(f'cmp/service-d-pair-{i}.jpg', f'心靈引渡人・桌機（{i + 1}／3）', label='服務頁對照')
for i in range(3): img(f'cmp/course-d-pair-{i}.jpg', f'希塔基礎 DNA・桌機（{i + 1}／3）', label='課程頁對照')
img('cmp/services-d-pair.jpg', '服務總覽・桌機', label='總覽對照')
img('cmp/training-d-pair.jpg', '課程總覽・桌機', label='總覽對照')
for i in range(2): img(f'cmp/service-m-pair-{i}.jpg', f'心靈引渡人・手機（{i + 1}／4）', label='手機對照')
img('cmp/course-m-pair-0.jpg', '希塔基礎 DNA・手機（1／4）', label='手機對照')

h2('2.2 G2：第一屏完成選擇')
p('位置以「屏」為單位（0.84 表示在第一個畫面 84% 的高度）。')
rows = [['頁面', '桌機：價格／按鈕', '設計稿', '手機：底部購買列', '手機購買列內容']]
for k, nm in [('service', '心靈引渡人'), ('course', '希塔基礎 DNA'), ('services', '服務總覽'), ('training', '課程總覽')]:
    d, m = R[f'{k}-1440'], R[f'{k}-390']
    rows.append([nm, f"{d['first']['price']}／{d['first']['cta']}", f"{d['mock_first']['price']}／{d['mock_first']['cta']}", ('✅ 可見' if (m['mbar'] or {}).get('visible') else '—'), (m['mbar'] or {}).get('text', '—')])
tbl(rows, [1.6, 1.9, 1.4, 1.6, 3])
note('課程總覽的第一個價格在 1.36 屏，和設計稿相同：第一屏是課程地圖的標題與說明。PRD-006 的 G2 只要求兩個詳細頁。')
img('fs-service-d.jpg', '心靈引渡人・桌機第一屏（預設選「方案 B 主力推薦」）', label='第一屏')
img('fs-course-d.jpg', '希塔基礎 DNA・桌機第一屏', label='第一屏')
B.append({'t': 'p', 'text': '　'})
img('fs-service-bar.jpg', '捲過購買框後，頂部出現精簡購買列：目前章節、選擇的方案、金額與預約按鈕', label='精簡購買列')

h2('2.3 G3：金額正確')
p('自動點選每一個方案與次數（服務 3×4＝12 組）、每一個報名類型與人數（課程 6×3＝18 組），讀購買框、頂部購買列、手機底部購買列三處的金額，和算式比對；課程另外比對每種報名類型解鎖的加碼禮數量。')
rows = [['方案', '×1', '3次9折', '6次85折', '12次8折']]
for a in range(3):
    rows.append([['方案 A', '方案 B', '方案 C'][a]] + [next(x['box'] for x in s['prices'] if x['a'] == a and x['b'] == b) for b in range(4)])
tbl(rows, [1.6, 1.8, 1.8, 1.8, 1.8])
rows = [['報名類型', '單人', '雙人', '四人', '加碼禮']]
V = ['基礎班', '三階', '三階＋造物主與我（師資班必修）', '三階+顯化與豐盛', '五門課合報', '基礎班複訓（其他老師學生）']
for a in range(6):
    rows.append([V[a]] + [next(x['box'] for x in c['prices'] if x['a'] == a and x['b'] == b) for b in range(3)] + [str(next(x['gifts'] for x in c['prices'] if x['a'] == a))])
tbl(rows, [3.2, 1.6, 1.6, 1.6, 1])
p('合報現折只適用基礎班（文案集的費用表）；其他報名類型選雙人、四人時金額不變，人數按鈕變淡。')
p(f'**順帶找到的設計稿錯誤：**設計稿在課程頁先選「雙人」再回到「單人」，金額會變成 {c["mock_back"]}（把單人那一列的學費當成折扣）。正式站沒有這個問題（回到單人＝{c["back"]}）。')

h2('2.4 G4：文字逐字')
p(f'擷取四頁 .dir-e 範圍內所有文字節點，以及圖片替代文字與按鈕標籤，共 {R["_text"]["n"]} 段不重複的文字，逐段比對 src/data.ts、src/content/*.ts（文案集轉出的 offerings.ts、Boostime 原文的 commerce.ts、見證 testimonials-v3.ts）與本機的網站文案集。金額、數字、箭頭不算。')
tbl([['比對不到的文字', '說明']] + [[t, '方案名＋時長的組合（購買列的「目前選擇」）' if '・' in t else '圖片替代文字：頁名＋第幾張'] for t, _ in R['_text']['bad']], [4.5, 5])
note('方案名稱、套票、報名類型等文字來自 Boostime 預約頁，不在文案集裡，上線前要客戶書面同意（第 5 節第 1 項）。')

h2('2.5 G5：專業不過頭')
ul('見證文字卡：服務頁 ' + str(len(s['cards'])) + ' 則、課程頁 ' + str(len(c['cards'])) + ' 則，全部是第 1 級（感受、老師風格），逐字照三合一圖。第 2、3 級只在最後的三合一圖組裡。',
   '「個人經驗分享，感受因人而異」：見證章下方 1 處；打開原始截圖時，燈箱下方也顯示（服務頁、課程頁都有驗）。',
   '動畫只有兩種：閱讀進度線、重點句金線（第十六版減量）。系統設定「減少動態」時，頁面加上 static，不載入 GSAP。',
   '頁面文字維持文案集原文（含冰山 5%／95% 與 θ 波形圖）；「文案修改建議」docx 等客戶回覆後再改。')

h2('2.6 G6：可及性')
tbl([['檢查', '結果'],
     ['方案、報名類型用原生 radio（可聚焦、方向鍵切換），次數與人數按鈕有 aria-pressed', OK],
     ['燈箱：點開、左右鍵切換（1／3 → 2／3）、關閉按鈕；Esc 由原生 <dialog> 處理', OK],
     ['所有圖片都有替代文字（裝飾圖為空字串）', OK + '（缺 alt：0）'],
     ['手機 390 寬沒有橫向捲動（scrollWidth − clientWidth）', OK + '（四頁都是 0）'],
     ['手機章末補充區塊預設收合、桌機預設展開', OK]], [6.5, 3])

h2('2.7 G7：效能')
rows = [['頁面', '尺寸', '第一屏照片', 'LCP（毫秒）', 'LCP 元素']]
for k, nm in [('service', '心靈引渡人'), ('course', '希塔基礎 DNA'), ('services', '服務總覽'), ('training', '課程總覽')]:
    for w in (1440, 390):
        x = R[f'{k}-{w}']
        rows.append([nm, '桌機' if w == 1440 else '手機', str(x['photos']), str((x['lcp'] or {}).get('t')), (x['lcp'] or {}).get('el', '')[:6]])
tbl(rows, [2, 1, 1.4, 1.6, 1.6])
ul('形象照依螢幕寬度只下載一張（<picture> 的 media），經 next/image 輸出 640px 寬的 WebP。修正前手機會同時下載桌機與手機兩張。',
   '證書、見證圖組、原始截圖延後載入；燈箱用 1400px 寬的 WebP，點開才下載。設計稿素材 14 MB，轉檔後全部 88 張共 6.2 MB。',
   '用 curl 抓伺服器輸出的 HTML：章節標題、FAQ、注意事項、價格都在裡面，沒有 JavaScript 也看得到。')
note('LCP 是本機正式建置、沒有限速的數字，只用來比較，不代表真實手機。實機與慢速 4G 尚未測試（第 4 節）。')

h2('2.8 G8：不影響其他頁')
p('17 個路由（首頁、兩個總覽、7 個服務、7 個課程）全部回應 200；只有試行的 4 頁使用新版面，其他 12 個詳細頁與首頁維持原樣。pnpm lint 沒有警告、pnpm build 通過、pnpm content:check 全部規則通過。')

h2('2.9 G9：量得到')
tbl([['按鈕位置', 'offering', 'plan', 'qty']] + [[t['from'], t['offering'], str(t['plan']), str(t['qty'])] for t in s['track']] + [[t['from'], t['offering'], str(t['plan']), str(t['qty'])] for t in c['track']], [2.4, 2.4, 2.4, 1.4])
p('事件由全站的 SiteInteractions 送出（Vercel Analytics 與 dataLayer），總覽頁的預約按鈕也帶 offering。Vercel 的自訂事件需要 Pro 方案，目前方案還沒確認（PLN-009 §9.4）。')

h1('3. 和設計稿不同的地方（實作時的決定）')
tbl([['項目', '設計稿', '正式站', '原因'],
     ['頁首、頁尾', '設計稿自己的簡化版', '網站原有的 Header／Footer', '全站一致；Logo 換新由另一個工作階段處理'],
     ['課程單人金額', '回到單人會變 NT$ 0', '正確', '設計稿錯誤'],
     ['形象照', '桌機、手機兩張都載入', '每種螢幕只載入一張', '效能'],
     ['先行體驗的社群與節目', '沒有連結', '連到文案集提供的網址', '可用'],
     ['深色模式', '沒有', '四頁固定淺色版面', '設計稿只有淺色（PRD-006 §4）'],
     ['服務總覽的排序', '—', '不再依首頁選過的對象把服務排到最前面；改用「依需求」篩選（網址 ?need=1～4 可預選）', '照設計稿；舊的 ServicesSection 保留到試行結束'],
     ['右下角 LINE 浮動按鈕', '沒有', '保留，位在手機底部購買列上方；某些捲動位置會蓋到按鈕邊緣', '全站元件，待決定是否在這四頁隱藏']], [1.8, 2, 3, 2.8])

h1('4. 還沒驗證的事')
ul('真實手機（iOS Safari、Android Chrome、LINE 內建瀏覽器）與慢速 4G。',
   '螢幕閱讀器（VoiceOver）實際朗讀順序。',
   '目標客群看頁面的反應（PLN-009 §9.4 建議找 3–5 位）。',
   'Vercel 方案能否記錄自訂事件。',
   '開發模式（pnpm dev）在桌面 App 內建瀏覽器裡沒有 hydrate；正式建置正常。推測是內建瀏覽器的環境問題，與這次改動無關，但沒有進一步確認。')

h1('5. 上線前要客戶確認（擋上線）')
tbl([['#', '事項', '影響'],
     ['1', '方案名稱、套票、報名類型、贈禮的文字可以用在官網（來自 Boostime，不在文案集）', '購買框文字'],
     ['2', '內文效果說法與見證分級：見「文案修改建議」docx', '頁面文字'],
     ['3', '套票折扣的進位方式（目前四捨五入）、合報現折能否和其他優惠疊加', '金額'],
     ['4', '預約頁「NT$ 9,500 起」等起價的意思（官網不照抄起價）', '金額一致'],
     ['5', '「500+ 人次」的正確說法', '第一屏數字'],
     ['6', '形象照、證書、書封用在官網的授權', '圖片'],
     ['7', '購買框下方流程四個圖示的短標（「文案修改建議」1-7）', '購買框清楚度'],
     ['8', '文案集沒有標價的五項服務，總覽頁改用商城價目表的最低～最高價', '總覽價格']], [0.4, 7, 2.1])

h1('附錄：檔案位置')
tbl([['項目', '位置'],
     ['需求與評估框架', 'docs/01_product-requirements/PRD-006_proposal-e-trial-pages.md'],
     ['開發文件', 'docs/04_execution-plans/PLN-009_proposal-e-commerce-detail-pages.md'],
     ['驗收紀錄', 'docs/07_acceptance-and-qa/ACC-009_proposal-e-trial-acceptance.md'],
     ['驗收腳本與量測結果', 'docs/07_acceptance-and-qa/screenshots/ACC-009/（metric.js、summary.json、截圖）'],
     ['程式', 'src/components/commerce/、src/content/commerce.ts、evidence.ts、testimonials-v3.ts、lib/price.ts、lib/offering-select.ts'],
     ['圖片', 'public/images/offerings/（由 scripts/offerings/convert-assets.mjs 產生）']], [2.6, 7])
p('（完）')
json.dump({'title': '豐盛之翼學苑官網 提案 E 兩頁試行 驗收報告', 'footer': '豐盛之翼學苑官網｜ACC-009 提案 E 兩頁試行 驗收報告', 'blocks': B}, open(OUT / 'acc1.json', 'w'), ensure_ascii=False, indent=1)
print('blocks', len(B))
