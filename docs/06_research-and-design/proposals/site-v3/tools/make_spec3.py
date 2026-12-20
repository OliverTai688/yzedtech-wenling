# 產生 spec3.json：豐盛之翼學苑官網 介面提案最終版（選定 D，首頁不動）Before／After
import json, pathlib
exec(open(pathlib.Path(__file__).parent / '_prefix.py').read())
ov = {}
for r, key in zip(json.load(open(V / 'metric-ov.json')), [(v, p, w) for p in ('services', 'training') for w in (1440, 390) for v in ('before', 'd')]):
    ov[key] = r['metric']
MO = lambda v, pg, w=1440: ov.get((v, pg, w), {})

# ───────── 封面 ─────────
B.append({'t': 'title', 'sub': '豐盛之翼學苑官網｜介面提案最終版', 'text': '最終版：好讀的長文頁＋一行一項的總覽頁（首頁維持現況）'})
tbl([['項目', '內容'],
     ['日期', '2026-12-19'],
     ['選定版本', '整合版 D（v3.1）：從第一輪 A 金光編輯、B 豐盛旅程、C 金箔卡匣整合而來，避免巢狀卡片'],
     ['範圍', '服務總覽、7 個服務詳細頁、培訓課程總覽、7 門課程詳細頁、合作夥伴頁；桌機 1440＋手機 390'],
     ['不在範圍', '首頁：維持現在正式站的版本（RES-005 故事舞台），本提案不改動'],
     ['截圖', 'Before：正式站同版（7faf579）。After：最終版的 HTML 設計稿'],
     ['文字規則', '設計稿上的字全部由程式從網站現有文案（src/data.ts、src/content/*）取出，沒有新寫或改寫；圖片位置是素材佔位，藍色圓點是設計註記'],
     ['狀態', '提案；尚未改動正式站']], [1, 5])

bs, ds = M('before', 'service'), M('d', 'service')
h2('摘要')
ul('**選定 D 作為最終版。**第一輪三個方向都偏向卡片牆；D 把三者的優點留下、外框拿掉：畫面上的「面」只有一層，分層靠字級、細線和留白。',
   '**首頁不動。**本提案只改子頁：服務與課程的總覽頁、詳細頁，以及合作夥伴頁。',
   f'**總覽頁（服務、課程）改成一行一項的索引清單。**服務頁的卡片 {MO("before","services")["cards"]} → 0 個、課程頁 {MO("before","training")["cards"]} → 0 個；課程頁原本要切頁籤才看得到的靈氣、工作坊、直覺力，現在一次看完四個系列。',
   f'**詳細頁（服務、課程）改成 Medium 式長文。**以服務頁為例：收合中的區塊 {bs["closed"]} → {ds["closed"]} 個（只剩常見問題和注意事項）；內文 {bs["bodyPx"]:.0f} → {ds["bodyPx"]:.0f}px、行高 {bs["lineH"]} → {ds["lineH"]}、每行 {bs["cpl"]} → {ds["cpl"]} 字；價格從「點開才看得到」變成第一屏。',
   f'**頁面變長是刻意的。**原本收起來的內容現在直接攤開，服務詳細頁從 {bs["screens"]} 屏變成 {ds["screens"]} 屏；左邊目錄、右邊費用欄跟著捲動，任何位置都能跳章節或預約。',
   '**文字一字不改**，全部由程式從網站現有文案取出。')

# ───────── 一、為什麼選 D ─────────
h1('一、為什麼選 D')
p('四個版本放在同一個服務詳細頁（心靈引渡人）上比較，桌機 1440：')
rows = [['', 'Before 現況', 'A 金光編輯', 'B 豐盛旅程', 'C 金箔卡匣', '**D 最終版**']]
vs = ('before', 'a', 'b', 'c', 'd')
rows.append(['有框或底色的區塊'] + [str(M(v, 'service')['cards']) for v in vs])
rows.append(['卡片最深層數'] + [str(M(v, 'service')['depth']) for v in vs])
rows.append(['收合中的區塊'] + [str(M(v, 'service')['closed']) for v in vs])
rows.append(['內文字級／行高'] + [f"{M(v, 'service')['bodyPx']:.0f}px／{M(v, 'service')['lineH']}" for v in vs])
rows.append(['每行字數'] + [str(M(v, 'service')['cpl']) for v in vs])
rows.append(['價格第一次出現（桌機／手機）', '要點開才看得到', '2.5／3.4 屏', '2.5／2.4 屏', '0.2／0.6 屏', '0.6／0.9 屏'])
tbl(rows, [2.4, 1.5, 1.5, 1.5, 1.5, 1.5])
ul('**C 最快看到價格，但有 21 個卡片**，整頁像儀表板；A 的方案區有框中框；B 整站深色、玻璃卡多。',
   '**D 是唯一同時做到「0 個卡片」和「價格在第一屏」的版本**，而且內文最好讀（字大、行高寬、每行 38 字）。',
   '**D 保留了三個方向的優點：**C 的「決策資訊放第一屏、主要行動一直找得到」、A 的「章節編號、第一段放大、引言排版、sticky 目錄」、B 的「羅盤與金線」視覺語彙（在課程頁變成希塔三階的金線階梯）。')
note('量測方式：同一支程式在每個版本上量。卡片＝寬 140px、高 70px 以上、有自己的底色、陰影或三邊以上的框，並有圓角；圖片、按鈕、全幅色帶不算。每行字數＝段落寬度÷字級，中文長文一般建議 30–40 字。')

# ───────── 二、原則 ─────────
h1('二、最終版的設計原則')
tbl([['#', '原則', '怎麼做'],
     ['1', '畫面上的「面」只有一層', '頁面底色就是唯一的面；不在區段裡再放框，也不做卡片包卡片'],
     ['2', '分層靠字級、細線、留白', '章節：小號金色編號＋大標題；清單：每項上方一條細線；方案：細線分欄，主力方案只多一條金線'],
     ['3', '列表一行一項', '服務、課程、靈氣系列都用索引清單：編號｜名稱與副標｜原文簡介｜行動，細線分隔，不做卡片牆'],
     ['4', '長文閱讀欄 30–40 字', '內文欄 680px、18px 襯線字、行高 1.9，每行約 38 字'],
     ['5', '讀字的地方不動', '詳細頁只有閱讀進度條、目錄跟隨、方案與步驟的一次性進場；內文段落不做動畫'],
     ['6', '主要行動一直找得到', '桌機右側費用欄（價格區間＋立即預約）sticky；手機底部固定一條價格＋按鈕'],
     ['7', '只收查詢型內容', '常見問題、注意事項用細線展開列；方案、步驟、見證、課綱全部攤開'],
     ['8', '同一套版型，全站共用', '7 個服務、7 門課程共用同一支 OfferingDetail，改一次全部生效']], [0.4, 2.4, 7])

# ───────── 三、量測 ─────────
h1('三、量測：Before／最終版')
rows = [['頁面', '版本', '卡片數', '內文字級', '行高', '每行字數', '收合區塊', '頁長（屏）']]
def mrow(cap, m, ver):
    return [cap, ver, str(m['cards']), f"{m['bodyPx']:.0f}px" if m['bodyPx'] else '—', str(m['lineH']) if m['lineH'] else '—', str(m['cpl']) if m['cpl'] else '—', str(m['closed']), str(m['screens'])]
for pg, cap in (('services', '服務總覽'), ('training', '培訓課程總覽')):
    rows.append(mrow(cap, MO('before', pg), 'Before')); rows.append(mrow('', MO('d', pg), '**最終版**'))
for pg, cap in (('service', '服務詳細頁'), ('course', '課程詳細頁'), ('partners', '合作夥伴')):
    rows.append(mrow(cap, M('before', pg), 'Before')); rows.append(mrow('', M('d', pg), '**最終版**'))
tbl(rows, [1.6, 1.2, 0.9, 0.9, 0.8, 0.9, 0.9, 0.9])
note('總覽頁的「收合區塊」在 Before 是頁尾與選單的展開項；培訓課程總覽的最終版沒有長段落，所以字級、行高、每行字數不適用（—）。最終版的課程總覽變長，是因為原本藏在頁籤裡的三個系列直接攤開。')

# ───────── 四、服務總覽 ─────────
h1('四、服務總覽：Before／After')
img('comp2/ov-services.jpg', None, '左：Before（7 張卡片、3 欄）；右：最終版（依一對一／團體療癒／祈福分組的索引清單）。', maxh=480)
pins(['開頭改用閱讀欄排：小標「7 大服務系統」、大標題、原文說明。',
      '分組跳轉列：01 一對一、02 團體療癒、03 祈福，純文字、底線分隔，點了捲到該組（取代膠囊頁籤；三組同時看得到，不用切換）。',
      '每組左邊是 sticky 的組名，右邊是一行一項：編號、服務名稱（｜前）與副標（｜後）、原文簡介、「了解詳細服務說明」。滑鼠滑過一列時，該服務的封面圖跟著游標浮出（圖中第 2 列為示意）。'])

# ───────── 五、服務詳細 ─────────
h1('五、服務詳細頁：Before／After')
img('comp2/service.jpg', None, '左：Before 第一屏；右：最終版。第一屏就有服務名稱、引言、四個事實（含價格區間）和預約按鈕。', maxh=470)
pins(['第一屏：標題、副標、原文引言、導言，下面一列四個事實（服務型態、服務規格、專屬交付、方案與費用），全部是原文；用細線分欄，不放框。',
      '左側目錄：純文字、sticky，捲到哪一章就亮哪一章（手機隱藏，改看頂部進度條）。',
      '右側費用欄：「方案與費用」＋價格區間＋立即預約＋私訊諮詢，sticky；沒有外框和底色。',
      '章節：小號金色編號＋大標題；第一段放大成導言；清單「冒號前」加粗、每項上方一條細線。',
      '方案：三欄並排，用細線分欄；60／90／120 分鐘做成大數字；主力推薦的方案只多一條金線。',
      '步驟：01–04 大數字懸在內文欄左邊界外，標題與說明維持對齊。',
      '見證：原文引言放大，加一條金色左線（pull quote），不放進卡片；常見問題用細線展開列。'])
slices('d-service-d', 'After・服務詳細頁（桌機）')

# ───────── 六、培訓總覽 ─────────
h1('六、培訓課程總覽：Before／After')
img('comp2/ov-training.jpg', None, '左：Before（頁籤只顯示希塔系列，其他要切換；每門課一張卡）；右：最終版（四個系列一次看完）。', maxh=480)
pins(['開頭：小標「培訓課程」、大標題「成為療癒師，也成為自己生命的專家」、原文說明。',
      '系列跳轉列：希塔療癒系列、靈氣認證系列、工作坊、直覺力培訓，取代頁籤。',
      '希塔三階：基礎 → 進階 → 深度信念挖掘，畫成一條金線上的三個節點（進階路徑一眼看懂），每階有「了解詳細服務說明」與「報名」；下方保留「美國 THINK 官方希塔療癒認證導師」。',
      '靈氣認證系列：金錢、愛情、人魚三門課，一行一項。',
      '直覺力培訓：「即將推出」改成文字標記（細底線），旁邊是「搶先登記，開課通知我」；不用徽章和虛線框。'])

# ───────── 七、課程詳細 ─────────
h1('七、課程詳細頁：Before／After')
img('comp2/course.jpg', None, '左：Before 第一屏；右：最終版。版型與服務詳細頁相同，只換內容。', maxh=470)
pins(['第一屏同服務頁：標題、副標、引言、四個事實（授課形式、課程時長、專業認證、方案與費用）。',
      '左目錄、右費用欄同服務頁。',
      '表格：不畫格線框，只用表頭粗線與列間細線。',
      '10 大單元：01–10 大數字在欄外，單元名稱粗體、說明在下一行，像一份目錄。'])
slices('d-course-d', 'After・課程詳細頁（桌機）', limit=4)

# ───────── 八、夥伴 ─────────
h1('八、合作夥伴頁：Before／After')
img('comp2/partners.jpg', None, '左：Before 第一屏；右：最終版。', maxh=470)
pins(['開頭：團隊介紹用閱讀欄排，大標題＋原文介紹。',
      '每位老師一列：照片與文字左右交錯；照片在捲動時 sticky。「專業背景」直接顯示，「特色與擅長」「提供服務項目」收在細線展開列。'])
slices('d-partners-d', 'After・合作夥伴頁（桌機）', limit=2)

# ───────── 九、手機 ─────────
h1('九、手機 390：Before／After')
h2('服務詳細頁')
img('comp2/service-m.jpg', None, '左：Before；右：最終版。手機底部固定一條「價格區間＋立即預約」，第一屏也看得到四個事實。', maxh=520)
h2('服務總覽')
img('comp2/ov-services-m.jpg', None, '左：Before（卡片直排）；右：最終版（組名＋一行一項）。只截前 1250px。', maxh=520)
h2('培訓課程總覽')
img('comp2/ov-training-m.jpg', None, '左：Before；右：最終版。希塔三階在手機改成直的金線。只截前 1250px。', maxh=520)

# ───────── 十、動效 ─────────
h1('十、GSAP 動畫規格')
tbl([['頁面', '動效', '觸發', '做法', '手機（< 768px）', '減少動態／LINE 瀏覽器'],
     ['總覽頁', '清單進場', '每組 top 80%', '每列 y 20 → 0、opacity，stagger 0.06s，0.5s', '保留', '直接顯示'],
     ['總覽頁', '游標預覽封面', '滑鼠移入清單', 'gsap.quickTo x／y 0.4s，跟隨游標', '關閉', '關閉'],
     ['培訓總覽', '希塔三階金線', '階梯 top 75%', '金線由左畫到右 1s，三個節點依序出現', '改直線，保留', '直接顯示'],
     ['詳細頁', '閱讀進度條', '整頁捲動', 'scaleX 0 → 1（scrub），頁首下方 2px 金線', '保留', '固定顯示'],
     ['詳細頁', '目錄跟隨', '每章 top 45%', '切換 .on', '目錄隱藏', '保留（非動畫）'],
     ['詳細頁', '方案欄進場', '方案區 top 80%', 'y 24 → 0、opacity，stagger 0.07s，0.5s', '保留', '直接顯示'],
     ['詳細頁', '步驟數字、見證引言', '各自 top 85%', '數字 x -12 → 0；引言 y 16 → 0，0.5–0.6s', '保留', '直接顯示'],
     ['夥伴', '照片展開', '每列 top 75%', 'clip-path inset(12%) → 0，1s；文字 stagger', '保留', '直接顯示']], [1, 1.6, 1.6, 3.6, 1.4, 1.6])
note('實作：寫在 gsap.matchMedia() 裡；prefers-reduced-motion 或 UA 含 "Line/" 時直接顯示最終畫面（設計稿用 ?static=1 示範）。首頁原有的 GSAP 故事舞台不動。可執行的程式碼在 proposals/site-v3/d-*.html 檔尾。')

# ───────── 十一、素材 ─────────
h1('十一、GPT 一致性素材清單')
note('STYLE: warm editorial wellness imagery for a Taiwanese healing academy. Palette strictly cream #FBF1DD, champagne gold #E7BE6C to deep bronze #8A5415, dark umber #1E130A for night scenes. Soft low morning backlight, gentle bloom and halation, fine gold line accents, subtle film grain, generous negative space. Calm, sincere, premium. NO text, NO logos, NO pink, NO purple, NO green, NO neon, NO crystal balls, NO tarot clichés. Faces only if specified, never identifiable.')
tbl([['編號', '用途', '尺寸', '主體提示詞（接在總風格後）'],
     ['S01', '服務詳細頁寬幅主圖（每個服務一張，同構圖換主體）', '21:9，2400×1030', 'A quiet ferry pier at dawn, calm water with one path of golden light toward the far shore, wide panoramic, subject in the center third'],
     ['T01', '課程詳細頁寬幅主圖（每門課一張）', '21:9，2400×1030', 'Sunlit study table with an open notebook and a small brass compass, linen curtains, wide panoramic, hands out of frame'],
     ['L01', '服務總覽游標預覽封面 ×7（同系列）', '4:3，1200×900', '奶油底中央一個金色物件＋柔光：渡口燈、羅盤、絲綢與光、多艘小船、輕煙、香水瓶、金色漣漪（依服務順序）'],
     ['L02', '課程游標預覽封面 ×7（同系列，選用）', '4:3，1200×900', '同 L01 構圖：書本、鑰匙、鏟子與光、金幣、鬱金香、貝殼、小圓桌（依課程順序）'],
     ['P01～07', '師資照片', '4:5', '真實照片，不用 AI；GPT 只生成統一的奶油色背景板']], [1.2, 3, 1.6, 5])

# ───────── 十二、套用 ─────────
h1('十二、套用到其他子頁')
tbl([['頁面', '套用的版型'],
     ['部落格文章、法律頁（隱私權、服務條款、免責聲明）', '詳細頁的閱讀欄（680px、左目錄、進度條；不放費用欄）'],
     ['部落格列表、見證、免費資源、媒體專訪', '總覽頁的索引清單（一行一項、細線分隔、分組跳轉列）'],
     ['關於、創辦人故事', '閱讀欄＋全幅照片；照片與文字交錯（同合作夥伴頁）'],
     ['首頁', '不動']], [4, 6])

# ───────── 十三、待確認 ─────────
h1('十三、需要客戶提供或確認')
ul('**同意以此版作為改版方向。**',
   '**師資照片 7 張**（之前已列待提供）。',
   '**手機底部固定列只放價格區間＋按鈕**，沒有額外文字；如果想加一句短標語，需要客戶提供原文。',
   '**服務與課程封面能否用 AI 生成**（人像不會用 AI）；如果不用封面，游標預覽可以關掉，清單本身不受影響。')

# ───────── 十四、實作範圍 ─────────
h1('十四、實作範圍')
tbl([['批次', '內容', '涉及檔案'],
     ['1', '共用元件：閱讀欄（目錄、費用欄、進度條、手機底部列）、章節標題、細線清單、方案欄、步驟、引言、展開列；索引清單、分組跳轉列', 'src/components/page/*、src/components/offering/*'],
     ['2', '7 個服務、7 門課程的詳細頁（共用 OfferingDetail，一次改完）', 'src/components/offering/*'],
     ['3', '服務總覽、培訓課程總覽改為索引清單；合作夥伴頁交錯列', 'src/components/ServicesSection、TrainingSection、about/*'],
     ['4', '部落格文章、法律頁沿用閱讀欄；列表頁沿用索引清單', 'app/blog/*、app/legal、src/components/*'],
     ['5', '素材替換、手機與 LINE 內建瀏覽器實測、效能量測（LCP、CLS）', 'public/*'],
     ['文件', '依 AGENTS.md：PRD → PLN → ACC，並更新 MAN-001', 'docs/*']], [0.8, 5.4, 3.4])
note('改動全部是版面與元件，不會改 src/data.ts 的文字；首頁的元件（src/components/stage/*）不動。')

h1('附錄：檔案位置')
tbl([['項目', '位置'],
     ['最終版設計稿（可開、可看動畫）', 'docs/06_research-and-design/proposals/site-v3/d-{services,service,training,course,partners}.html（加 ?static=1 直接看最終畫面）'],
     ['截圖', 'docs/06_research-and-design/proposals/site-v3/screens/'],
     ['研究與決策紀錄', 'docs/06_research-and-design/RES-006_site-v3-three-directions.md'],
     ['第一輪三方向、整合版 v3.1 的 docx', '同資料夾的「…_v3_第一輪三方向.docx」「…_v3.docx」'],
     ['本文件', 'docs/06_research-and-design/proposals/site-v3/豐盛之翼學苑_官網介面提案_最終版.docx']], [3, 6.5])
p('（完）')

json.dump({'title': '豐盛之翼學苑官網 介面提案最終版', 'footer': '豐盛之翼學苑官網｜介面提案最終版', 'blocks': B}, open(OUTDIR / 'spec3.json', 'w'), ensure_ascii=False, indent=1)
print('blocks', len(B), 'imgs', sum(1 for b in B if b['t'] == 'img'))
