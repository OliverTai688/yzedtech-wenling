# 產生 spec.json：豐盛之翼學苑官網 v3 三介面提案（Before／After）
import json, pathlib, sys
V = pathlib.Path(__file__).resolve().parent / 'work'  # 中間檔：copy.json、cut.json、find.json、audit.json、cut/、comp/
sys.path.insert(0, str(V))
from content import svc_names  # noqa: E402

cut = {pathlib.Path(p[0]).stem: (p[1], p[2]) for r in json.load(open(V / 'cut.json')) for p in r.get('parts', [])}
find = {}
for r in json.load(open(V / 'find.json')):
    if r.get('find') is not None:
        find[(r['url'].split('/')[-1].split('?')[0] or 'before', r['width'])] = r['find']
audit = json.load(open(V / 'audit.json'))
copy = json.load(open(V / 'copy.json'))
B = []


def h1(t, br=True): B.append({'t': 'h1', 'text': t, 'br': br})
def h2(t): B.append({'t': 'h2', 'text': t})
def h3(t): B.append({'t': 'h3', 'text': t})
def p(t): B.append({'t': 'p', 'text': t})
def note(t): B.append({'t': 'note', 'text': t})
def ul(*items): B.append({'t': 'ul', 'items': list(items)})
def tbl(rows, widths, header=True):
    # Pages 會把「標題後面直接接表格」的表格推到下一頁，中間墊一段
    if B and B[-1]['t'] in ('h1', 'h2', 'h3'):
        B.append({'t': 'p', 'text': '　'})
    B.append({'t': 'table', 'rows': rows, 'widths': widths, 'header': header})


def img(path, label=None, caption=None, maxw=900, maxh=540, size=None):
    path = str(V / path)
    if size is None:
        stem = pathlib.Path(path).stem
        size = cut.get(stem)
    w, h = size
    k = min(maxw / w, maxh / h)
    B.append({'t': 'img', 'path': path, 'w': round(w * k), 'h': round(h * k), 'label': label, 'caption': caption})


def slices(prefix, label, caps, limit=99):
    i = 0
    while f'{prefix}-{i}' in cut and i < limit:
        img(f'cut/{prefix}-{i}.jpg', f'{label}（{i + 1}）' if i else label, caps[i] if i < len(caps) else None)
        i += 1


COMP = (1600, 1235)
COMPM = (1700, 1312)

# ───────── 封面 ─────────
B.append({'t': 'title', 'sub': '豐盛之翼學苑官網｜整站介面提案 v3', 'text': '三介面提案：讓官網逛起來更流暢'})
tbl([['項目', '內容'],
     ['日期', '2026-12-19'],
     ['範圍', '全站 28 個網址（首頁、品牌與夥伴、7 項服務、7 門課程、資源、部落格、法律頁），設計稿做首頁、服務詳細頁（心靈引渡人）、課程詳細頁（希塔基礎 DNA）、合作夥伴頁，各含桌機 1440 與手機 390'],
     ['截圖', 'Before：本機正式建置（與 https://yzedtech-wenling.vercel.app 同版 7faf579）。After：三個方向的 HTML 設計稿'],
     ['文字規則', '設計稿上的字全部由程式從網站現有文案（src/data.ts、src/content/*）取出，沒有新寫或改寫；圖片位置是素材佔位，藍色圓點是設計註記'],
     ['狀態', '提案，待選方向；尚未改動正式站']], [1, 5])

h2('摘要')
ul('**問題不在字多，而在字的排法。**現況幾乎每頁都是窄欄＋一長串收合列，讀起來像文件。服務頁平均有 3.4k–4.5k 字、課程頁 4.3k–6.1k 字收在手風琴裡，連「方案與費用」也收著：用程式在服務頁找「NT$ 2,600」，桌機與手機都找不到看得見的位置。',
   '**文案不能改寫，所以靠版面減量。**三個方向都用同一套手法：選一句原文當標題、第一句當引言、其餘收進第二層；價格、時長、堂數改成大數字；清單改成卡片或藥丸標籤。',
   '**三個方向：**A 金光編輯（雜誌式長頁＋左側金色目錄）、B 豐盛旅程（深色夜航＋渡口航線、羅盤與學習地圖）、C 金箔卡匣（bento 卡片＋錨點列＋卡堆見證）。',
   '**我的推薦（待你決定）：C 當骨架，借 A 的章節編號與引言排版，B 的羅盤只留在首頁。**C 把「多少錢、多久、怎麼上」放在第一屏，研究上最直接改善轉換；A 的閱讀節奏讓長段落好讀；B 的動態最有記憶點，但整站都用會拖慢閱讀和手機效能。評分見第八節。',
   '**素材：**列出 GPT 用的一套總風格提示詞與 15 組素材提示詞（第十節）。師資照片要用真實照片，不用 AI 生成人像。')

# ───────── 一、來由與現況 ─────────
h1('一、來由與現況盤點')
p('需求：「網頁與子網頁很多地方文字太多，請整體推論進行三介面提案，讓官網形象逛起來更加流暢，也可以規劃 GSAP 動畫，維持一致性；素材列出來請 GPT 做一致性素材，動畫用 code，重點在 layout 和設計想法點子。」')
p('我用無頭瀏覽器把 28 個網址各開桌機與手機兩種尺寸，量每頁的畫面數、看得到的字數、最擠的一屏字數、80 字以上的長段落數，以及收在未展開區塊裡的字數。')
rows = [['網址', '桌機畫面數', '看得到的字數', '最擠一屏', '手機最擠一屏', '長段落', '收合中的字數']]
mob = {r['url']: r for r in audit if r['width'] == 390}
for r in audit:
    if r['width'] != 1440:
        continue
    path = r['url'].replace('http://localhost:3101', '') or '/'
    if path.startswith('/blog/'):
        continue
    m = mob.get(r['url'], {})
    rows.append([path, f"{r['screens']}", f"{r['visibleChars']}", f"{r['maxPerScreen']}", f"{m.get('maxPerScreen', '')}", f"{r['longParas']}", f"{r['hiddenChars']}"])
tbl(rows, [3, 1.2, 1.4, 1.2, 1.4, 1, 1.4])
note('部落格文章頁的內文不在 <main> 量測範圍內，數字不準，所以不列。字數只算畫面上的中文與英數字，不含導覽列與頁尾。')
h2('看下來的四個問題')
ul('**版型單一：**除了首頁，幾乎每頁都是置中窄欄＋手風琴。沒有圖、沒有節奏變化，頁面之間也分不出差異。',
   '**決策資訊被收起來：**服務與課程頁的「方案與費用」「適合誰」「怎麼上課」排在第 3–8 個收合列裡，想報名的人要一個個點開。',
   '**長段落沒有切點：**/partners、/start 有 8–10 段 80 字以上的段落，手機上最擠的一屏超過 450 字。',
   '**首頁中段太滿：**03「三階段」那一屏 548 字，是全站最擠的一屏。')
slices('before-service-d', 'Before 服務詳細頁（桌機）', ['第一屏還好，但往下全是收合列：方案、步驟、見證、常見問題都要點開才看得到。', '展開前的樣子：每一列只有標題，看不出價格與時長。'], limit=2)
img('cut/before-partners-d-1.jpg', 'Before 合作夥伴頁（桌機）', '每位老師一大段長文，手機上一屏超過 450 字。')

# ───────── 二、參考 ─────────
h1('二、同類型參考')
p('研究看了 11 個同類型網站（身心靈、療癒、教練培訓、wellness 度假）和 6 個得獎或高評價的捲動敘事網站，全部有實際打開。動畫手法來自得獎頁與製作說明文，不是逐格看過。')
note('最需要注意的一點：參考網站的卡片幾乎都靠品牌自己寫的「一句話摘要」撐起來。本案文案不能改寫，這招沒辦法照搬；每張卡片只能放原文的標題、小標、第一句，或數字和圖示。')
tbl([['網站', '它怎麼處理長內容', '本案可以借的'],
     ['SHA Wellness Clinic', '方案詳細頁用「選擇器」切換價格卡，不放大表格', '服務方案用選擇器或三欄比較，手機一次看一個'],
     ['Kamalaya', '17 項療程說明全部平鋪（反例）', '當「沒做漸進揭露」的對照'],
     ['Aman Wellness', '單欄長捲動，理念 → 單項 → 組合 → 場地；卡片格式全站統一', '全站卡片格式統一，一致感的主要來源'],
     ['Co-Active Training Institute', '證照路徑畫成編號三步驟', '希塔「基礎 → 進階 → 挖掘」畫成階梯'],
     ['Kripalu', 'mega menu 內放圖卡；服務與培訓學校在導覽上分開', '「療癒服務／證照培訓」兩條動線分開'],
     ['zen place（日）', '依困擾進入服務；認證放在「学ぶ」群組', '對應首頁四個需求入口'],
     ['Diamond Rose Sanctuary（CSSDA SOTD）', '兩張結構完全相同的靜修卡，日期與費用固定位置', '課程卡同格式，日期、費用位置固定'],
     ['Maxima Therapy（Awwwards SOTD）', '轉盤切換方案的探索裝置', '金翼羅盤當首頁的需求導覽'],
     ['TrueKind（Awwwards／FWA／GSAP SOTD）', 'SplitText 文字 reveal、卡片顏色擴張成整頁轉場、DrawSVG', '服務卡 → 詳細頁的擴張轉場；羅盤線稿逐筆畫出'],
     ['Horeca（Codrops 製作文）', '方案卡堆疊、手風琴標題黏住、對內建瀏覽器的退路', 'LINE 內建瀏覽器要有不靠動畫的版本'],
     ['Renée Crown「Science & Love」', '長文不拆頁，靠章節節奏與單句節拍', '品牌理念、文齡老師故事頁']], [2.2, 3.6, 3.6])
h2('研究上的根據（NN/g、Baymard、WCAG）')
tbl([['模式', '研究說', '本案怎麼用'],
     ['長頁＋sticky 側欄目錄', 'Baymard：桌機建議展開區段＋sticky 目錄。NN/g：側欄目錄可 sticky，並標出目前章節', '服務／課程詳細頁桌機骨架（A）'],
     ['水平 tabs', 'Baymard：核心內容放在 tabs 裡常被漏看。只適合同格式子項切換', '不用 tabs 切大區段。C 的頂部列是「跳到該段」的錨點，內容全部在頁面上'],
     ['手風琴', 'NN/g：適合只需讀少數幾段、彼此獨立的內容（FAQ）；多數人都要讀的不要收', '只收常見問題、注意事項；方案、步驟、見證攤開'],
     ['比較表', 'NN/g：少量固定選項適合；手機約只能比 2 個', '三種方案、希塔三階、三種靈氣'],
     ['漸進揭露', 'NN/g：兩層最好，三層以上容易迷路', '總覽 → 詳細頁，詳細頁內最多再一層'],
     ['注意力分布', 'NN/g 眼動：57% 時間在第一屏，74% 在前兩屏', '前兩屏放：是什麼、多少錢／多久、怎麼預約'],
     ['Scrolljacking', 'NN/g：改寫捲動＋要讀字的組合問題最大', '方案、價格、FAQ 一律正常捲動；釘住只用在開場或圖像段落'],
     ['減少動態', 'WCAG 2.3.3：非必要動畫要能關掉', 'prefers-reduced-motion 時全部改成直接顯示']], [1.8, 4, 3.6])
note('找不到根據的兩項：bento grid 沒有找到研究；常被引用的「固定 CTA 列提升 7.9%」查不到原始來源，不引用。')

# ───────── 三、共同原則 ─────────
h1('三、三個方向的共同原則')
h2('文字')
ul('**一個字都不新寫。**標題、引言、標籤全部取自網站現有文案；設計稿由程式取字，避免手抄出錯。',
   '**減量靠「選哪一句當什麼」：**原文段落第一句（到第一個句號）當引言放大，其餘收進「＋ 展開」；清單的冒號前當標籤、冒號後當內容；表格欄位拆成大數字。',
   '**按鈕只用現有文字：**「立即預約」「私訊諮詢」「報名」「商城」「服務項目」「培訓課程」都已存在於文案中。新版型若需要新的短標籤（例如「看全部」），列入第十一節待客戶提供，暫時用圖示（＋、→、↗）代替。')
h2('資訊層級')
ul('**前兩屏一定看得到：**服務名稱與引言、價格區間、時長、上課方式、預約按鈕。',
   '**攤開：**卡點、方案、步驟、見證。**收合：**常見問題、注意事項（這兩類本來就是查詢用）。',
   '**最多兩層：**卡片 → 詳細頁，詳細頁內只再收一層，不做「tab 裡再放手風琴」。')
h2('動效')
ul('只動 transform 與 opacity；時間 150／250／500ms，進場 stagger 70ms；每屏最多兩個循環動畫。',
   '**釘住（pin）只用在圖像段落**（首頁羅盤、步驟橫向捲動、見證卡堆），而且只在桌機 768px 以上；方案、價格、FAQ 永遠正常捲動。',
   'prefers-reduced-motion 或 LINE 內建瀏覽器：全部跳過動畫，直接顯示最終畫面（設計稿用 ?static=1 示範）。',
   'ScrollTrigger 一律寫在 gsap.matchMedia() 裡，離開斷點自動清掉，避免手機殘留釘住。')
h2('配色與品牌')
ul('沿用奶油底 #FBF1DD、金色 gold-100 #FCE7A8 → gold-700 #8A5415、深棕 #2E2318；第二個行動用銀色按鈕，不用 LINE 綠或粉色。',
   '金翼羅盤（public/brand 的四張 SVG）是全站唯一的圖騰，三個方向都拿它當視覺錨點。')

# ───────── 四、三方向總覽 ─────────
h1('四、三個方向總覽')
tbl([['', 'A 金光編輯', 'B 豐盛旅程', 'C 金箔卡匣'],
     ['一句話', '像一本金色雜誌：大字引言、章節編號、左側目錄跟著走', '像一趟夜航：深淺交替的「站」，渡口航線、羅盤、學習地圖', '像一盒金箔卡片：第一屏 bento 把決策資訊排成卡'],
     ['骨架', '12 欄非對稱格線；詳細頁＝左 260px sticky 目錄＋右側章節', '全幅「站」交替深色與奶油色；頂部 6 站路線列', 'bento 首屏＋sticky 錨點列＋卡片格'],
     ['處理長文的方式', '第一句放大當引言，其餘「＋ 展開」；清單排成兩欄細線列表', '每站只放標題＋一句＋藥丸標籤；圖像說故事', '每張卡一個事實；數字放大；FAQ 卡片點開'],
     ['招牌動效', '標題遮罩 reveal、圖片 clip-path 展開、目錄進度跟隨', '航線 stroke 畫出、步驟橫向釘住捲動、羅盤指針轉向', 'bento 進場、見證卡堆滑走、錨點列 Flip'],
     ['參考', 'Aman、Kamalaya（反例）、Renée Crown、Baymard 目錄研究', 'Co-Active、Maxima Therapy、TrueKind、Vibrant Wellness', 'SHA、Diamond Rose、Horeca、Kripalu'],
     ['素材需求', '中：每頁一張直式主視覺', '高：全幅深色背景、插畫；圖不到位就撐不起來', '低–中：小方圖與數字為主，圖少也成立'],
     ['風險', '桌機很好讀，手機目錄要改成橫向列', '深色段落閱讀疲勞；釘住段落在手機要關掉；效能', 'bento 若卡片數量不對會顯得零碎']], [1.2, 3, 3, 3])

# ───────── 五～七：各方向 ─────────
DIRS = {
    'a': ('A 金光編輯', [
        ('1', '首屏左右分割：左側大字標題與原文引言，右側直式主視覺（右上大圓角，呼應翅膀弧線）。'),
        ('2', '三個事實橫條：把原文清單「服務型態／服務規格／專屬交付」冒號前當小標、冒號後當內容。'),
        ('3', 'sticky 金色目錄：列出所有原文段落標題，捲到哪一章就亮哪一章（手機改成頂部橫向列）。'),
        ('4', '章節編號 01–07 用金色描邊大數字；卡點段落的第一句放大成引言，四個卡點排成兩欄細線列表。'),
        ('5', '方案三欄：60／90／120 分鐘做成 64px 金色大數字，主力推薦的方案 B 頂部一條金線。'),
        ('6', '見證：左側分類、右側大字引言，不用卡片框，像雜誌的引言頁。'),
    ], [
        ['標題遮罩 reveal', 'h2 進入畫面 85%', 'y 24 → 0、opacity 0 → 1，0.7s power2.out', '保留（較短 0.5s）', '直接顯示'],
        ['主視覺展開', '頁面載入', 'clip-path inset(100% 0 0 0) → 0，1.2s power3.inOut', '保留', '直接顯示'],
        ['目錄跟隨', '每章 top 40% 到 bottom 40%', '切換 .on；左側金色進度條', '頂部橫向列自動捲到目前章節', '保留（非動畫）'],
        ['數字計數', '方案卡進入畫面', '60／90／120 從 0 數上去，0.8s', '保留', '直接顯示'],
    ]),
    'b': ('B 豐盛旅程', [
        ('1', '全幅深色開場：夜色渡口背景（B-S01），中央只放服務名稱、引言、預約按鈕。'),
        ('2', '6 站路線列：站名就是原文的段落標題，走過的站點亮、目前這站發光；手機只顯示目前站名。'),
        ('3', '卡點站：一句原文＋四個卡點做成藥丸標籤，右邊是「小船在漩渦裡打轉」的金線插畫，直接畫出原文的比喻。'),
        ('4', '方案站：三個方案是航線上的三個渡口（微光啟航／核心破浪／深海重塑），金色航線隨捲動畫出來。'),
        ('5', '步驟站：四張步驟卡橫向排，桌機釘住後用捲動往左推；手機改成可滑動的卡片列。'),
        ('6', '見證站：深色玻璃卡，一張大的放全文，兩張小的只放標題。'),
    ], [
        ['航線畫出', '方案站 top 70% → bottom 40%', 'stroke-dashoffset L → 0（scrub），三個渡口依序浮現', '關閉，改成直排卡片', '直接顯示'],
        ['步驟橫向捲動', '步驟站 top 15%', 'pin＋x 往左，長度＝卡片總寬（scrub 1）', '關閉，改原生橫滑', '直接顯示'],
        ['路線列', '每站 top 50%', '切換 .on／.done', '只顯示目前站名', '保留'],
        ['羅盤指針（首頁）', '羅盤段落置中', 'pin 1600px，指針轉 45° → 135° → 225°，對到四個需求', '關閉，改四張卡', '直接顯示'],
    ]),
    'c': ('C 金箔卡匣', [
        ('1', 'bento 首屏：大卡放服務名稱、引言、兩顆按鈕；周圍卡片各放一個事實。'),
        ('2', '價格卡用金箔底：方案表最低價「NT$ 2,600」放大，後面接最高價，第一屏就知道價格區間。'),
        ('3', 'sticky 錨點列：原文段落標題做成膠囊，點了跳到該段（不是切換內容的 tabs，內容全部在頁面上）。'),
        ('4', '方案三張卡：每張都有自己的預約按鈕；主力推薦用金箔底。'),
        ('5', '見證卡堆：三張疊在一起，捲動時最上面一張滑走、下一張頂上（桌機），手機改成左右滑。'),
        ('6', '常見問題卡：四張一排，只放問題，點「＋」展開答案。'),
    ], [
        ['bento 進場', '頁面載入', 'y 30 → 0、opacity，stagger 0.06s，0.6s', '保留', '直接顯示'],
        ['見證卡堆', '卡堆 top 25%', 'pin 900px；上層 yPercent -120、rotate -4°，下層 scale 0.96 → 1', '關閉，改橫滑', '直接顯示'],
        ['錨點列 Flip', '點擊膠囊', 'Flip.from 0.35s，選中狀態滑過去', '保留', '直接切換'],
        ['卡片微傾', '滑鼠移入', 'gsap.quickTo rotateX／Y ±3°', '不適用', '關閉'],
    ]),
}
CAP = {
    'service': '服務詳細頁（心靈引渡人）', 'home': '首頁', 'course': '課程詳細頁（希塔基礎 DNA）', 'partners': '合作夥伴頁',
}
for n, (d, (name, pins, motion)) in enumerate(DIRS.items()):
    h1(f'{"五六七"[n]}、方向 {name}')
    pd, pm = find.get((f'{d}-service.html', 1440)), find.get((f'{d}-service.html', 390))
    note(f'程式量測：服務頁第一次看得到「NT$ 2,600」的位置，桌機距頁首 {pd:.1f} 屏、手機 {pm:.1f} 屏（1 屏＝一個視窗高）。現況桌機與手機都看不到，要點開「服務方案與費用規格」才出現。')
    h2('Before／After：服務詳細頁第一屏')
    img('comp/service.jpg', None, '左上是現況，其餘三張是三個方向；這一頁只看本方向那一格。', size=COMP, maxh=440)
    h2(f'After：{name}・服務詳細頁全頁')
    h3('設計註記（對應圖上藍色圓點）')
    tbl([['#', '說明']] + [[a, b] for a, b in pins], [0.4, 9])
    slices(f'{d}-service-d', f'After {name}・服務詳細頁（桌機）', [])
    h2(f'After：{name}・首頁、課程頁、夥伴頁')
    for pg in ('home', 'course', 'partners'):
        img(f'cut/{d}-{pg}-d-0.jpg', f'After {name}・{CAP[pg]}', None)
    h2('GSAP 動畫規格')
    tbl([['動效', '觸發', '做法', '手機（< 768px）', '減少動態']] + motion, [1.6, 2, 3.6, 2, 1.4])

h1('Before／After：首頁、課程頁、夥伴頁、手機版')
for pg, cap in (('home', '首頁第一屏'), ('course', '課程詳細頁第一屏'), ('partners', '合作夥伴頁第一屏')):
    h2(cap)
    img(f'comp/{pg}.jpg', None, '左上 Before 現況；右上 A；左下 B；右下 C。', size=COMP)
h2('手機 390：服務詳細頁')
img('comp/service-m.jpg', None, '由左到右：Before、A、B、C。C 在第一屏就看得到價格與時長。', size=COMPM)
h2('手機 390：首頁')
img('comp/home-m.jpg', None, '由左到右：Before、A、B、C。', size=COMPM)

# ───────── 八、評分 ─────────
h1('八、比較評分與推薦')
p('評分項目與權重沿用 RES-002（各頁三提案評分）。每項 1–5 分，乘上權重換算成 100 分。分數是我依設計稿與研究的判斷，不是使用者測試結果。')
SC = [('轉化路徑', 25, 4, 3, 5, 'C 第一屏就有價格、時長與兩顆按鈕；A 價格在第 3 章；B 要走到第 3 站'),
      ('文字密度與漸進揭露', 20, 4, 3, 4, 'A、C 都只收 FAQ／注意事項；B 每站字最少，但見證、方案細節被拿掉太多'),
      ('動效指向 CTA', 15, 3, 5, 4, 'B 的航線最後停在預約；C 卡堆後接 FAQ；A 動效偏閱讀'),
      ('品牌光感', 15, 4, 5, 3, 'B 的夜色金光最有記憶點；C 的金箔較商業'),
      ('手機體驗', 15, 4, 3, 4, 'B 深色段落長、釘住段落需改寫；A 目錄改橫列即可'),
      ('效能與無障礙風險', 10, 5, 2, 4, 'B 有三個 pin 與全幅背景圖；A 幾乎只有進場動畫')]
rows = [['項目', '權重', 'A', 'B', 'C', '理由']]
tot = [0, 0, 0]
for name, w, a, b, c, why in SC:
    rows.append([name, str(w), str(a), str(b), str(c), why])
    for i, s in enumerate((a, b, c)):
        tot[i] += w * s / 5
rows.append(['合計（100）', '100', f'{tot[0]:.0f}', f'{tot[1]:.0f}', f'{tot[2]:.0f}', ''])
tbl(rows, [2, 0.7, 0.6, 0.6, 0.6, 5])
h2('推薦：C 當骨架，混入 A 與 B 各一樣')
ul('**C 的 bento 首屏與錨點列**用在所有服務、課程詳細頁：決策資訊在第一屏，錨點列讓長頁可跳讀。',
   '**A 的排版**用在章節內部：章節編號、第一句放大引言、兩欄細線列表、雜誌式見證。這讓卡片之外的長段落有閱讀節奏。',
   '**B 的羅盤**只放在首頁的「四個需求」段落（桌機釘住、手機改卡片），課程總覽借 B 的學習地圖畫希塔三階。其他頁不用深色夜航，避免閱讀疲勞與效能負擔。')
note('這是我的推薦，方向請你和客戶決定。也可以只選單一方向照做；設計稿三套都能獨立成立。')

# ───────── 九、GSAP 實作 ─────────
h1('九、GSAP 動畫實作方式')
p('專案已經裝了 gsap 與 @gsap/react（首頁故事舞台在用）。新增的動效沿用同一套寫法，集中在一個 hook，讓每頁只宣告「哪些元素要什麼效果」。')
tbl([['項目', '做法'],
     ['外掛', 'ScrollTrigger（已用）、Flip（C 的錨點列）。GSAP 3.13 起外掛免費，SplitText、DrawSVG 也可用，但這次設計不依賴它們'],
     ['斷點', 'gsap.matchMedia({ desktop: "(min-width: 768px)", reduce: "(prefers-reduced-motion: reduce)" })；pin 只寫在 desktop 分支'],
     ['LINE 內建瀏覽器', '以 UA 含 "Line/" 判斷，直接加 html.no-motion，與 reduced-motion 同處理'],
     ['首屏', '首屏元素用 CSS 先顯示，動畫只做 from 的位移，避免 JS 沒跑時一片空白（也有利 LCP）'],
     ['清理', 'useGSAP 的 scope 自動 revert，換頁時不殘留 pin'],
     ['程式碼', '設計稿 HTML 內附可執行的 GSAP 片段（見 proposals/site-v3/*.html 檔尾 <script>），實作時搬進 src/components/motion/']], [1.6, 8])
B.append({'t': 'note', 'text': '範例（C 見證卡堆）：mm.add("(min-width: 768px)", () => { const cards = gsap.utils.toArray(".stack .card").reverse(); const tl = gsap.timeline({ scrollTrigger: { trigger: ".stack", start: "top 25%", end: "+=900", scrub: true, pin: true } }); cards.slice(0, -1).forEach((c, i) => tl.to(c, { yPercent: -120, rotate: -4, opacity: 0 }).to(cards[i + 1], { scale: 1, y: 0, opacity: 1 }, "<")); });'})

# ───────── 十、GPT 素材 ─────────
h1('十、GPT 一致性素材清單')
p('做法：先用「總風格提示詞」生成 2–3 張定調圖，挑一張當參考圖；之後每張都附上這張參考圖＋金翼羅盤 SVG，再接各自的主體描述。這樣光線、色溫、顆粒感會一致。')
h2('總風格提示詞（每張都要貼）')
note('STYLE: warm editorial wellness imagery for a Taiwanese healing academy. Palette strictly cream #FBF1DD, champagne gold #E7BE6C to deep bronze #8A5415, dark umber #1E130A for night scenes. Soft low morning backlight, gentle bloom and halation, fine gold line accents, subtle film grain, generous negative space on one side for text. Calm, sincere, premium but not luxury-hotel. NO text, NO letters, NO logos, NO watermarks. NO pink, NO purple, NO green, NO neon, NO crystal balls, NO tarot clichés, NO stock-photo smiles. Faces only if specified, never identifiable.')
h2('各素材提示詞')
A = [
    ['A-H01', 'A 首頁主視覺（右半版）', '4:5，1440×1800', 'A pair of abstract golden wings made of light unfolding over a cream sky at dawn, wing shape echoing the reference emblem, empty space at left'],
    ['A-S01', 'A 服務主視覺', '4:5，1200×1500', 'A quiet ferry pier at dawn, calm water reflecting a single path of golden light toward the far shore, no people'],
    ['A-T01', 'A 課程主視覺', '4:5，1200×1500', 'Sunlit study table with open notebook, pen and a small brass compass, soft morning light through linen curtains, hands out of frame'],
    ['B-H01', 'B 首頁全幅背景', '16:9，2560×1440', 'Night sky in dark umber, faint golden wings of light spreading from the center, tiny gold dust particles, very dark edges for text overlay'],
    ['B-S01', 'B 服務全幅背景', '16:9，2560×1440', 'Night harbor with a small wooden boat, one beam of golden light on the water leading to the opposite shore, mostly dark, center left empty'],
    ['B-S02', 'B 卡點插畫', '4:3，1600×1200，透明背景', 'Fine gold line illustration on transparent background: a small boat circling inside a gentle whirlpool, single-weight 2px strokes, no fill'],
    ['B-T01', 'B 課程全幅背景', '16:9，2560×1440', 'Ten golden stars connected by a dotted gold route across a dark umber night sky, constellation feeling, center empty'],
    ['C-H01', 'C 首頁主視覺', '1:1，1600×1600', '3D bas-relief of the reference golden wing-compass emblem, brushed champagne gold on cream paper, soft studio light, slight shadow'],
    ['C-S01', 'C 服務小方圖', '1:1，1200×1200', 'Still life: wireless headphones and a glass of warm water on cream linen, a thin gold thread across, morning light'],
    ['共用-01～07', '7 項服務封面（同系列）', '3:2，1500×1000', '同一構圖：奶油底中央一個金色物件＋光暈。物件依序為：渡口燈（心靈引渡人）、羅盤（靈性解讀）、絲綢與光（靈性按摩）、多艘小船（人生推進器）、輕煙（煙供祈福）、香水瓶（五行香水）、金色漣漪（豐盛靈氣）'],
    ['共用-08～14', '7 門課程封面（同系列）', '3:2，1500×1000', '同上構圖，物件為：一顆星（希塔基礎）、兩顆星（進階）、深井中的光（深度挖掘）、金幣光暈（金錢靈氣）、鬱金香（愛情靈氣）、貝殼與水光（人魚靈氣）、圓桌與燭光（工作坊）'],
    ['A-I01～04', '首頁四個需求圖示', 'SVG 線稿，48×48', '金色 1.75px 單線圖示：家（家庭與孩子）、雙心（感情）、上升階梯（事業）、新芽（新手）。建議設計師描成 SVG，GPT 只出草圖'],
    ['T-01', 'C 金箔紙紋（可平鋪）', '1024×1024 tile', 'Seamless tileable texture of subtle gold leaf on cream handmade paper, very low contrast'],
    ['T-02', 'B 金色光塵疊層', '2560×1440，透明 PNG', 'Sparse golden dust particles and soft bokeh on transparent background, for overlay'],
    ['P-01～07', '師資照片統一處理', '4:5', '不生成人像。請老師提供真實照片後，用同一張奶油色背景板與金色細框統一調色；GPT 只生成背景板'],
]
tbl([['編號', '用途', '尺寸', '主體提示詞（接在總風格後）']] + A, [1.2, 2, 1.6, 6])
note('對應關係：設計稿上每個佔位圖的左下角都標了編號（例如 A-S01），與上表一致。選定方向後只需要做該方向的素材＋共用素材。')

# ───────── 十一、待確認 ─────────
h1('十一、需要客戶提供或確認')
ul('**選方向：**A、B、C，或推薦的混合版。',
   '**師資照片 7 張**（src/content/partners.ts 的 photo 欄位，三修時已列待提供）。',
   '**首頁 H03「依主確認書移除」的區塊**：三修時還在等夥伴確認，這次提案的首頁設計稿沒有動到那些區塊的取捨。',
   '**新版型可能需要的短標籤**（目前用圖示代替）：卡片上的「看全部」、「展開」、見證卡堆的「下一則」。若客戶不提供，就維持圖示。',
   '**B 方向的站名**直接用原文段落標題，比較長；若要短站名（例如兩個字），需客戶提供。',
   '**AI 生成素材的使用意願**：是否同意主視覺與封面用 AI 生成（師資與見證照片不會用 AI）。')

# ───────── 十二、下一步 ─────────
h1('十二、選定後的實作範圍')
tbl([['批次', '內容', '涉及檔案'],
     ['1', '共用元件：bento／事實卡、錨點列、章節標題、引言、＋展開、動效 hook', 'src/components/page/*、src/components/motion/*'],
     ['2', '服務詳細頁 7 頁、課程詳細頁 7 頁（共用 OfferingDetail，一次改完）', 'src/components/offering/*'],
     ['3', '首頁四個需求段落（羅盤）、合作夥伴頁、新手入門', 'src/components/stage/*、app/partners、app/start'],
     ['4', '素材替換、手機與 LINE 內建瀏覽器實測、效能量測', 'public/*'],
     ['文件', '依 AGENTS.md：PRD → PLN → ACC，並更新 MAN-001', 'docs/*']], [0.8, 5, 3.6])
note('文案仍只取自客戶的網站文案集；這次的改動全部是版面與元件，不會改 src/data.ts 的文字。')

# ───────── 附錄 ─────────
h1('附錄：檔案位置')
tbl([['項目', '位置'],
     ['設計稿 HTML（可開、可看動畫）', 'docs/06_research-and-design/proposals/site-v3/{a,b,c}-{home,service,course,partners}.html'],
     ['設計稿截圖', 'docs/06_research-and-design/proposals/site-v3/screens/'],
     ['研究筆記', 'docs/06_research-and-design/RES-006_site-v3-three-directions.md'],
     ['本文件', 'docs/06_research-and-design/proposals/site-v3/豐盛之翼學苑_官網三介面提案_v3.docx']], [3, 6.5])
p('（完）')

json.dump({'title': '豐盛之翼學苑官網 三介面提案 v3', 'footer': '豐盛之翼學苑官網｜三介面提案 v3', 'blocks': B}, open(pathlib.Path(__file__).parent / 'spec.json', 'w'), ensure_ascii=False, indent=1)
print('blocks', len(B), 'imgs', sum(1 for b in B if b['t'] == 'img'), 'scores', [round(t) for t in tot])
