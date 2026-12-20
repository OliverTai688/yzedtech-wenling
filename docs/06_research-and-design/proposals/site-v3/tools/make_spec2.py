# 產生 spec2.json：豐盛之翼學苑官網 v3.1 整合版提案（沉浸＋閱讀，避免巢狀卡片）Before／After
import json, pathlib, sys
V = pathlib.Path(__file__).resolve().parent / 'work'  # 中間檔：cut.json、d2.json、metric.json、cut/、comp/、comp2/
OUTDIR = pathlib.Path(__file__).parent

cut = {}
for f in ('cut.json', 'd2.json'):
    for r in json.load(open(V / f)):
        for pth, w, h in r.get('parts', []):
            cut[pathlib.Path(pth).stem] = (w, h)
metric = {}
for r in json.load(open(V / 'metric.json')):
    u = r['url']
    pg = 'home'
    for k, s in (('service', 'personal-1on1'), ('course', 'theta-basic'), ('partners', 'partners')):
        if s in u or f'-{k}.html' in u:
            pg = k
    ver = 'before' if 'localhost' in u else u.split('/')[-1][0]
    metric[(ver, pg, r['width'])] = r['metric']
compsize = json.load(open(V / 'comp2' / 'sizes.json'))
B = []


def h1(t, br=True): B.append({'t': 'h1', 'text': t, 'br': br})
def h2(t): B.append({'t': 'h2', 'text': t})
def h3(t): B.append({'t': 'h3', 'text': t})
def p(t): B.append({'t': 'p', 'text': t})
def note(t): B.append({'t': 'note', 'text': t})
def ul(*items): B.append({'t': 'ul', 'items': list(items)})


def tbl(rows, widths, header=True):
    if B and B[-1]['t'] in ('h1', 'h2', 'h3'):
        B.append({'t': 'p', 'text': '　'})
    B.append({'t': 'table', 'rows': rows, 'widths': widths, 'header': header})


def img(path, label=None, caption=None, maxw=900, maxh=540, size=None):
    full = str(V / path)
    if size is None:
        size = cut.get(pathlib.Path(path).stem) or compsize.get(pathlib.Path(path).name)
    w, h = size
    k = min(maxw / w, maxh / h)
    B.append({'t': 'img', 'path': full, 'w': round(w * k), 'h': round(h * k), 'label': label, 'caption': caption})


def slices(prefix, label, caps=(), limit=99):
    i = 0
    while f'{prefix}-{i}' in cut and i < limit:
        img(f'cut/{prefix}-{i}.jpg', f'{label}（{i + 1}）' if i else label, caps[i] if i < len(caps) else None)
        i += 1


def pins(rows):
    h3('設計註記（對應圖上藍色圓點）')
    tbl([['#', '說明']] + [[str(n + 1), t] for n, t in enumerate(rows)], [0.4, 9])


M = lambda v, pg, w=1440: metric.get((v, pg, w), {})

# ───────── 封面 ─────────
B.append({'t': 'title', 'sub': '豐盛之翼學苑官網｜整站介面提案 v3.1', 'text': '整合版：沉浸的總覽頁＋好讀的長文頁'})
tbl([['項目', '內容'],
     ['日期', '2026-12-19'],
     ['版本', 'v3（A 金光編輯／B 豐盛旅程／C 金箔卡匣 三方向）→ v3.1：依回饋「三個方向都偏向 nested-card」整合成一版 D'],
     ['範圍', '首頁、服務詳細頁（心靈引渡人）、課程詳細頁（希塔基礎 DNA）、合作夥伴頁，桌機 1440＋手機 390；版型可套用到全站 28 個網址'],
     ['截圖', 'Before：本機正式建置（與正式站同版 7faf579）。After：D 的 HTML 設計稿'],
     ['文字規則', '設計稿上的字全部由程式從網站現有文案（src/data.ts、src/content/*）取出，沒有新寫或改寫；圖片位置是素材佔位，藍色圓點是設計註記'],
     ['狀態', '提案；尚未改動正式站']], [1, 5])

bs, ds, cs = M('before', 'service'), M('d', 'service'), M('c', 'service')
h2('摘要')
ul('**回饋：**第一輪的三個方向都偏向 nested-card，也就是卡片包卡片、整頁都是卡片牆。這一版把三個方向整合成一版 D：**畫面上的「面」只有一層**，分層靠字級、細線和留白，不靠外框和底色。',
   '**兩種模式，依頁面性質分工：**總覽頁（首頁、合作夥伴）走**體驗互動**：需求舞台捲動轉向、服務清單滑過浮出封面、老師照片捲動展開。長文頁（服務、課程詳細頁）走 **Medium 式閱讀**：單欄、大字、寬行距，左邊目錄、右邊費用欄，跟著捲動。',
   f'**服務頁量測（Before → D）：**收合中的區塊 {bs.get("closed")} → {ds.get("closed")} 個（只剩常見問題和注意事項）；內文字級 {bs.get("bodyPx"):.0f} → {ds.get("bodyPx"):.0f}px；行高 {bs.get("lineH")} → {ds.get("lineH")}；每行字數 {bs.get("cpl")} → {ds.get("cpl")} 字；價格從「點開才看得到」變成第一屏（距頁首 0.6 屏）。有框或有底色的區塊：D 0 個，第一輪 C 方案 {cs.get("cards")} 個。',
   f'**頁面變長是刻意的。**原本收起來的 3.4k–4.5k 字現在直接攤開，所以 D 的服務頁有 {ds.get("screens")} 屏（Before {bs.get("screens")} 屏），但每一屏都好讀，也隨時看得到目錄和預約按鈕。這是 Medium 式長文的取捨：寧可長而好讀，也不要短而要一直點開。',
   '**文字仍然一字不改**，全部由程式從網站現有文案取出。')

# ───────── 一、原則 ─────────
h1('一、回饋與整合原則')
h2('什麼是 nested-card，為什麼要避免')
ul('**nested-card**：卡片裡再放卡片或膠囊，例如方案卡裡有徽章、bento 格裡有小框、深色區塊裡有玻璃卡。每多一層框，就多一圈內距和邊線。',
   '**它造成的問題：**每一層框都在搶注意力，看不出哪個最重要；手機上內距一層層疊加，文字欄被擠窄；整頁像儀表板，不像品牌網站。',
   '**第一輪的狀況：**C 的服務頁有 21 個有框或有底色的區塊、B 有 10 個、A 的方案區有框中框。多數在 DOM 裡沒有真的包兩層，但視覺上就是一格一格的卡片牆，這正是你說的「偏向 nested-card」。')
h2('D 遵守的現代網站原則')
tbl([['#', '原則', '在 D 裡怎麼做'],
     ['1', '畫面上的「面」只有一層', '頁面底色就是唯一的面；區段之間用全幅色帶（奶油／深夜棕）切換，不在區段裡再放框'],
     ['2', '分層靠字級、細線、留白', '章節：小號金色編號＋32px 標題；清單：上方一條細線；方案：細線分欄，主力方案只多一條金線'],
     ['3', '卡片只給重複項目，而且裡面不再有框', 'D 的四頁都沒有卡片；服務、課程列表改成「一行一項」的索引清單'],
     ['4', '閱讀欄寬 30–40 字', '內文欄 680px、18px 襯線字，每行約 38 字；行高 1.9（中文長文比英文需要更寬的行距）'],
     ['5', '讀字的地方不動', '長文頁只有閱讀進度條、目錄跟隨、方案與步驟的一次性進場；內文段落完全不做動畫'],
     ['6', '動畫用在總覽與導覽', '首頁需求舞台、服務清單的游標預覽、夥伴照片展開，都在「找方向」的頁面，不在「讀內容」的頁面'],
     ['7', '主要行動一直找得到', '桌機右側費用欄（價格區間＋立即預約）sticky；手機底部固定一條價格＋按鈕'],
     ['8', '只收查詢型內容', '常見問題、注意事項用細線展開列；方案、步驟、見證、課綱全部攤開']], [0.4, 2.4, 7])
h2('兩種模式怎麼分工')
tbl([['頁面類型', '模式', '版型', '動效'],
     ['首頁、合作夥伴、（之後）關於、新手入門', '體驗互動', '全幅場景、大字、照片與文字左右交錯、索引清單', '需求舞台釘住轉向、游標預覽、照片遮罩展開'],
     ['7 個服務、7 門課程、部落格文章、法律頁', 'Medium 式閱讀', '680px 單欄＋左目錄＋右費用欄；引言、步驟數字可以凸出欄外', '閱讀進度條、目錄跟隨；其餘一次性進場'],
     ['見證、資源、媒體列表', '索引清單', '一行一項、細線分隔，不做卡片牆', '進場 stagger']], [2.6, 1.4, 3.6, 3])
note('參考：Medium 的文章版面（單欄、內文欄約 680px、大字與寬行距、引言凸出欄外），以及第一輪研究筆記中的 Aman（全站格式統一）、Renée Crown（長文靠章節節奏）、Baymard 與 NN/g（長頁＋sticky 目錄、只收查詢型內容、讀字處不改寫捲動）。')

# ───────── 二、量測 ─────────
h1('二、量測：Before、第一輪 A／B／C、整合版 D')
p('用同一支程式在每個版本的桌機 1440 畫面上量：有框或底色的區塊數（卡片數）、卡片最深層數、內文的字級、行高、每行字數、收合中的區塊數、頁長（屏）。')
rows = [['頁面', '版本', '卡片數', '最深層數', '內文字級', '行高', '每行字數', '收合區塊', '頁長（屏）']]
names = {'before': 'Before', 'a': 'A', 'b': 'B', 'c': 'C', 'd': 'D 整合版'}
for pg, cap in (('service', '服務詳細頁'), ('course', '課程詳細頁'), ('partners', '合作夥伴'), ('home', '首頁')):
    for v in ('before', 'a', 'b', 'c', 'd'):
        m = M(v, pg)
        if not m:
            continue
        rows.append([cap if v == 'before' else '', ('**' + names[v] + '**') if v == 'd' else names[v], str(m['cards']), str(m['depth']), f"{m['bodyPx']:.0f}px", str(m['lineH']), str(m['cpl']), str(m['closed']), str(m['screens'])])
tbl(rows, [1.4, 1.2, 0.9, 0.9, 0.9, 0.7, 0.9, 0.9, 0.9])
note('卡片的判定：寬 140px、高 70px 以上，且有自己的底色、陰影或三邊以上的框，並有圓角；圖片、按鈕、全幅色帶不算。D 首頁的 3 個是羅盤的三圈圓環（裝飾）。第一輪 A／B／C 設計稿只做了頁面的前半，頁長不能直接比。每行字數＝段落寬度÷字級，中文長文一般建議 30–40 字。')

# ───────── 三～六：各頁 ─────────
h1('三、服務詳細頁：Before／After')
img('comp2/service.jpg', None, '左：Before 現況第一屏；右：D。D 的第一屏就有服務名稱、引言、四個事實（含價格區間）和預約按鈕。', maxh=470)
pins(['第一屏：標題、副標、原文引言、導言，下面一列四個事實（服務型態、服務規格、專屬交付、方案與費用），全部是原文；用細線分欄，不放框。',
      '左側目錄：純文字、sticky，捲到哪一章就亮哪一章（手機隱藏，改看頂部進度條）。',
      '右側費用欄：「方案與費用」＋價格區間＋立即預約＋私訊諮詢，sticky；沒有外框和底色。',
      '章節：小號金色編號＋大標題；第一段放大成導言；清單「冒號前」加粗、每項上方一條細線。',
      '方案：三欄並排，用細線分欄；60／90／120 分鐘做成大數字；主力推薦的方案 B 只多一條金線。比內文欄寬一點，方便比較。',
      '步驟：01–04 大數字懸在內文欄左邊界外，標題與說明維持對齊。',
      '見證：原文引言放大，加一條金色左線，像 Medium 的 pull quote；不放進卡片。常見問題用細線展開列，第一題預設打開。'])
slices('d-service-d', 'After D・服務詳細頁（桌機）')

h1('四、首頁：Before／After')
img('comp2/home.jpg', None, '左：Before 現況第一屏；右：D。', maxh=470)
pins(['開場：大字標題＋現有的金翼羅盤 SVG（不需要另做主視覺）；三個信任點用細線分欄；滑鼠圖示提示往下捲。',
      '需求舞台（深色全幅）：桌機釘住一屏，往下捲時羅盤指針依序轉向「家庭／感情／事業／新手」，左邊大數字與原文同步換頁，右邊刻度標出目前位置。手機改成四段直排。',
      '服務清單：一行一項（編號、名稱、原文簡介、箭頭），滑過時封面圖跟著游標浮出；課程用同樣的清單。',
      '見證：一次只放一則大字引言，下方用數字標示第幾則。'])
h3('需求舞台的四格分鏡（捲動時依序出現）')
img('comp2/stage.jpg', None, '桌機釘住一屏，捲動 2400px 走完四格；每換一格，文字由下往上浮入 0.4 秒。', size=tuple(compsize['stage.jpg']), maxh=470)
slices('d-home-d', 'After D・首頁（桌機）', limit=3)

h1('五、課程詳細頁：Before／After')
img('comp2/course.jpg', None, '左：Before 現況第一屏；右：D。版型與服務頁相同，只換內容。', maxh=470)
pins(['第一屏同服務頁：標題、副標、引言、四個事實（授課形式、課程時長、專業認證、方案與費用）。',
      '左目錄、右費用欄同服務頁。',
      '「核心原理與能力升級維度」表格：不畫格線框，只用表頭粗線與列間細線。',
      '10 大單元：01–10 大數字在欄外，單元名稱粗體、說明在下一行，像一份目錄。'])
slices('d-course-d', 'After D・課程詳細頁（桌機）', limit=4)

h1('六、合作夥伴頁：Before／After')
img('comp2/partners.jpg', None, '左：Before 現況第一屏；右：D。', maxh=470)
pins(['開頭：團隊介紹用閱讀欄排，大標題＋原文介紹。',
      '每位老師一列：照片與文字左右交錯；照片在捲動時 sticky，文字讀完才離開。「專業背景」直接顯示，「特色與擅長」「提供服務項目」收在細線展開列。'])
slices('d-partners-d', 'After D・合作夥伴頁（桌機）', limit=2)

h1('七、手機 390：Before／After')
h2('服務詳細頁')
img('comp2/service-m.jpg', None, '左：Before；右：D。D 手機底部固定一條「價格區間＋立即預約」，第一屏也看得到四個事實。', maxh=520)
h2('首頁')
img('comp2/home-m.jpg', None, '左：Before；右：D。需求舞台在手機上不釘住，改成四段直排。', maxh=520)

# ───────── 八、GSAP ─────────
h1('八、GSAP 動畫規格（D）')
tbl([['頁面', '動效', '觸發', '做法', '手機（< 768px）', '減少動態／LINE 瀏覽器'],
     ['長文頁', '閱讀進度條', '整頁捲動', 'scaleX 0 → 1（scrub），頁首下方 2px 金線', '保留', '固定顯示'],
     ['長文頁', '目錄跟隨', '每章 top 45%', '切換 .on', '目錄隱藏', '保留（非動畫）'],
     ['長文頁', '方案欄進場', '方案區 top 80%', 'y 24 → 0、opacity，stagger 0.07s，0.5s', '保留', '直接顯示'],
     ['長文頁', '步驟數字、見證引言', '各自 top 85%', '數字 x -12 → 0；引言 y 16 → 0，0.5–0.6s', '保留', '直接顯示'],
     ['首頁', '開場金翼', '載入', 'y 60、scale .9 → 1，1.2s power3.out；文字 stagger 0.07s', '保留', '直接顯示'],
     ['首頁', '需求舞台', '#stage 頂端', 'pin 2400px；progress 分四段，指針 rotate 180°＋90°×n，文字浮入 0.4s', '不釘住，直排', '直排、無動畫'],
     ['首頁', '服務清單游標預覽', '滑鼠移入清單', 'gsap.quickTo x／y 0.4s，跟隨游標', '關閉', '關閉'],
     ['夥伴', '照片展開', '每列 top 75%', 'clip-path inset(12%) → 0，1s；文字 stagger', '保留', '直接顯示']], [1, 1.6, 1.6, 3.6, 1.4, 1.6])
note('實作：寫在 gsap.matchMedia() 裡，pin 只在 (min-width: 768px)；prefers-reduced-motion 或 UA 含 "Line/" 時直接顯示最終畫面（設計稿用 ?static=1 示範）。可執行的程式碼在 proposals/site-v3/d-*.html 檔尾。')

# ───────── 九、素材 ─────────
h1('九、GPT 一致性素材清單（D）')
p('D 用到的素材比第一輪少：首頁開場直接用現有的金翼羅盤 SVG，不另做主視覺；長文頁每頁一張寬幅主圖；服務清單需要一組同系列封面。總風格提示詞沿用第一輪（附錄 A）。')
note('STYLE: warm editorial wellness imagery for a Taiwanese healing academy. Palette strictly cream #FBF1DD, champagne gold #E7BE6C to deep bronze #8A5415, dark umber #1E130A for night scenes. Soft low morning backlight, gentle bloom and halation, fine gold line accents, subtle film grain, generous negative space. Calm, sincere, premium. NO text, NO logos, NO pink, NO purple, NO green, NO neon, NO crystal balls, NO tarot clichés. Faces only if specified, never identifiable.')
tbl([['編號', '用途', '尺寸', '主體提示詞（接在總風格後）'],
     ['D-S01', '服務詳細頁寬幅主圖（每個服務一張，同構圖換主體）', '21:9，2400×1030', 'A quiet ferry pier at dawn, calm water with one path of golden light toward the far shore, wide panoramic, subject in the center third'],
     ['D-T01', '課程詳細頁寬幅主圖（每門課一張）', '21:9，2400×1030', 'Sunlit study table with an open notebook and a small brass compass, linen curtains, wide panoramic, hands out of frame'],
     ['D-H02', '服務清單游標預覽封面 ×7（同系列）', '4:3，1200×900', '奶油底中央一個金色物件＋柔光：渡口燈、羅盤、絲綢與光、多艘小船、輕煙、香水瓶、金色漣漪（依服務順序）'],
     ['D-H03', '創辦人照片', '4:5', '真實照片，不用 AI；統一奶油底與暖色調'],
     ['D-P01～07', '師資照片', '4:5', '真實照片，不用 AI；GPT 只生成統一的奶油色背景板'],
     ['—', '首頁開場、需求舞台中央', '—', '直接使用 public/brand 的 emblem-open.svg／emblem-mark.svg，不需生成']], [1.2, 3, 1.6, 5])

# ───────── 十、待確認 ─────────
h1('十、需要客戶提供或確認')
ul('**是否採用 D 的方向**（長文頁變長但攤開、總覽頁走體驗互動）。',
   '**師資照片 7 張、創辦人照片**（之前已列待提供）。',
   '**首頁 H03「依主確認書移除」的區塊**：還在等確認；D 的首頁設計稿沒有決定那些區塊的去留。',
   '**手機底部固定列只放價格區間＋按鈕**，沒有額外文字；如果客戶想加一句短標語，需要客戶提供原文。',
   '**主視覺與封面能否用 AI 生成**（人像不會用 AI）。')

# ───────── 十一、實作範圍 ─────────
h1('十一、選定後的實作範圍')
tbl([['批次', '內容', '涉及檔案'],
     ['1', '共用版型：閱讀欄（ReadingLayout：目錄、費用欄、進度條、手機底部列）、章節標題、細線清單、方案欄、步驟、引言、展開列', 'src/components/page/*、src/components/offering/*'],
     ['2', '套用到 7 個服務、7 門課程（共用 OfferingDetail，一次改完），部落格文章與法律頁沿用閱讀欄', 'src/components/offering/*、app/blog/[slug]、app/legal'],
     ['3', '首頁：需求舞台、服務與課程索引清單、單則見證；合作夥伴頁交錯列', 'src/components/stage/*、app/partners'],
     ['4', '素材替換、手機與 LINE 內建瀏覽器實測、效能量測（LCP、CLS）', 'public/*'],
     ['文件', '依 AGENTS.md：PRD → PLN → ACC，並更新 MAN-001', 'docs/*']], [0.8, 5.4, 3.4])
note('這次的改動全部是版面與元件，不會改 src/data.ts 的文字。')

# ───────── 附錄 A：第一輪 ─────────
h1('附錄 A：第一輪三方向（v3）')
p('第一輪提出三個方向，評分 A 79、B 70、C 82（評分項目沿用 RES-002）。回饋指出三者都偏向 nested-card，因此整合為 D：保留 C「決策資訊放第一屏」、A「章節編號與引言排版」、B「首頁羅盤舞台」三個優點，拿掉三者的卡片外框。')
tbl([['', 'A 金光編輯', 'B 豐盛旅程', 'C 金箔卡匣'],
     ['概念', '金色雜誌：大字引言、章節編號、左側目錄', '夜航：深淺交替的站、渡口航線、羅盤', 'bento 卡片：第一屏排出決策資訊'],
     ['D 保留的', '章節編號、第一段放大、引言排版、sticky 目錄', '首頁羅盤需求舞台', '價格與事實在第一屏、主要行動一直找得到'],
     ['D 拿掉的', '方案外框、見證區塊框', '深色玻璃卡、整站深色、三個 pin', 'bento 格、膠囊錨點列、卡堆、FAQ 卡']], [1.2, 3, 3, 3])
img('comp/service.jpg', '第一輪：服務詳細頁第一屏（Before／A／B／C）', None, size=(1600, 1235), maxh=470)

h1('附錄 B：檔案位置')
tbl([['項目', '位置'],
     ['整合版 D 設計稿（可開、可看動畫）', 'docs/06_research-and-design/proposals/site-v3/d-{home,service,course,partners}.html（加 ?static=1 直接看最終畫面、?step=0–3 看需求舞台各格）'],
     ['第一輪 A／B／C 設計稿', 'docs/06_research-and-design/proposals/site-v3/{a,b,c}-*.html'],
     ['截圖', 'docs/06_research-and-design/proposals/site-v3/screens/'],
     ['研究與決策紀錄', 'docs/06_research-and-design/RES-006_site-v3-three-directions.md'],
     ['本文件', 'docs/06_research-and-design/proposals/site-v3/豐盛之翼學苑_官網三介面提案_v3.docx']], [3, 6.5])
p('（完）')

json.dump({'title': '豐盛之翼學苑官網 整合版提案 v3.1', 'footer': '豐盛之翼學苑官網｜整合版提案 v3.1', 'blocks': B}, open(OUTDIR / 'spec2.json', 'w'), ensure_ascii=False, indent=1)
print('blocks', len(B), 'imgs', sum(1 for b in B if b['t'] == 'img'))
