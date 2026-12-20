# 豐盛之翼學苑：整站三方向介面提案參考研究（v3）

研究日期：2026-12-19
方法：WebSearch 找候選，WebFetch 逐一打開確認。打不開的網站沒有列入正文（見文末「未列入」）。

**先說限制**：WebFetch 只拿得到頁面的文字與結構，**看不到動畫、sticky 行為和實際視覺**。所以下面寫到「捲動／動畫手法」時，來源是 Awwwards／Codrops／Communication Arts 的得獎頁或製作說明，不是我親眼看到的；寫到「版面分層」時，是根據頁面結構推斷的。視覺上的判斷請以你自己打開瀏覽為準。

---

## 0. 一個先講在前面的發現

我看過的參考網站，幾乎都靠「品牌自己寫的一句話摘要」撐起卡片層：Kamalaya、SHA、Aman、Mindvalley 的卡片都是「標題＋一句短描述」，點進去才是長文。

本專案文案不能改寫、不能摘要，所以**這些網站的卡片做法沒辦法照搬**。卡片層只能放：文案集裡本來就有的標題、小標、第一句，或數字（堂數、時數、價格）和圖示。三個方向都要先面對這件事：每張卡片上能放什麼原文，要先從文案集盤點出來。

---

## 1. 同類型網站（11 個，皆已打開確認）

### 1-1 International Center for Reiki Training — https://www.reiki.org
- **長文案／多服務怎麼處理**：上方導覽六大區（Resources／Classes／Membership／Store…），Classes 是最大的區，底下 11 個子頁。課程頁（https://www.reiki.org/classes）只放篩選（tabs＋「課程等級」下拉）和開課列表，每筆列日期、時間、地點、老師；**各等級的說明放在另外的子頁**，列表頁本身幾乎沒有長文。
- **可借**：「開課時間表」和「課程說明」拆成兩種頁。課程說明頁可以很長，但想報名的人只要看時間表。
- **不適合**：視覺是早期網站風格，列表用星號分隔，質感跟本案差很遠；網站自稱 1,400 多頁，結構偏雜。

### 1-2 Kripalu Center — https://kripalu.org
- **處理方式**：六個 mega menu，每個下拉裡有一段短介紹、一個 CTA、子連結和一張精選圖片卡。首頁把所有服務收斂成三種入口（日間、過夜、課程與培訓），各一張卡。培訓另外放在「Explore Our Schools」，按學校分（瑜伽、阿育吠陀…）。另有 Newcomer's Guide（新手指南）。
- **可借**：(1) mega menu 裡放圖卡＋一句介紹，讓導覽本身就是分流；(2)「服務」和「培訓學校」在導覽上就分開，跟本案「療癒服務／證照培訓」兩條線很像；(3) 新手指南入口（本案已有 N01 新手入門，可對應）。
- **不適合**：課程目錄是行事曆式，量大才需要；本案服務只有 6 項、課程 6 種，不必做行事曆。

### 1-3 Esalen Institute — https://www.esalen.org
- **處理方式**：工作坊列表頁（https://www.esalen.org/workshops）用卡片，每張有輪播照片、帶領者、標題、日期、短描述、名額狀態（例如剩幾個位子、候補）。可按月份篩選，加 10 個主題分類，分頁 1/7。首頁是影片 hero＋全寬照片與大標題交替。
- **可借**：卡片上直接顯示「日期＋名額狀態」，主題工作坊列表可以參考；帶領者用圓形小頭像。
- **不適合**：首頁重複很多（同一個捐款故事出現三種長度），反而變長。這是反例：不要用重複來填版面。

### 1-4 Deepak Chopra — https://deepakchopra.com
- **處理方式**：導覽項目多（書、課程、21 天冥想、會員、文章…）。首頁由「小標籤（例如 NEW BOOK）＋大標＋短段落＋按鈕」的大圖區塊一塊一塊疊起來，最後是作者介紹。
- **可借**：「小標籤＋大標」的區塊格式很適合用文案集裡現成的分類詞當標籤（例如「證照培訓」「團體療癒」），不用另寫文字。
- **不適合**：導覽同時放了檔期活動和常設產品，層級混在一起；課程頁連結路徑還不一致。結構不夠乾淨，只借區塊格式。

### 1-5 SHA Wellness Clinic — https://www.shawellness.com
- **處理方式**：方案總覽（https://www.shawellness.com/en/health-programs/）上方是分類篩選（All／Longevity／Healthspan／Personalized），下面是卡片（icon＋分類標籤＋名稱＋一句話）。附加套裝另成一區。
- **方案詳細頁**（https://shawellness.com/en/rebalance-and-energize/）順序：hero（含起價、下載方案、預約）→ 適合誰 → 六張 icon 卡「你可以期待什麼」→ 四個「你想要的感受」→「設計你的體驗」：**用地點 tabs＋天數選擇，切換價格卡與包含項目清單** → 附加套裝 → 相關方案 → 收尾 CTA。頁面上沒有見證和 FAQ。
- **可借**：**方案表用「選擇器」取代大表格**：選了方案，下面只顯示那個方案的價格和內容。本案服務頁的方案表（例如一對一療癒的多種方案）很適合這樣做。
- **不適合**：價格區在頁面裡重複出現一次；醫療感比較重。

### 1-6 Kamalaya — https://www.kamalaya.com
- **處理方式**：方案頁（https://www.kamalaya.com/wellness-programs）分五大主題，另有「依目標瀏覽」（排毒、減壓、睡眠…）。卡片顯示名稱＋可選天數。部分方案有 Basic／Comprehensive 兩級。
- **方案詳細頁**（https://kamalaya.com/sacred-renewal/）順序：hero → 目標／適合誰／帶領者的短條列 → 長篇說明 → 圖片帶 → 包含項目＋**8／11／15 晚的比較表** → 約 17 項療程說明（平鋪，沒有收合）→ 注意事項長條列。
- **可借**：(1)「依主題」和「依目標」兩種入口並存；(2) 用比較表處理天數或方案差異。
- **不適合（反例）**：17 項療程說明和注意事項全部平鋪、價格又用條列重複一次，就是「文字太多」的典型，正好是本案要避免的。可以拿來當「沒做漸進揭露會怎樣」的對照。

### 1-7 Aman Wellness — https://www.aman.com/wellness
- **處理方式**：單欄長捲動，從抽象到具體：三大理念（身／心／靈）→ 依理念標記的單項體驗卡 → 多晚的療癒行程 → 場地（spa、別墅）→ 商店 → 禮賓聯絡。卡片格式統一：圖＋小型大寫分類標籤＋粗體標題＋短描述＋「Discover more」。
- **可借**：**「理念 → 單項 → 組合 → 場地」的分層順序**。本案可以對應成：品牌理念 → 單項服務 → 培訓課程 → 社群／部落格。卡片格式全站統一，也是一致感的主要來源。
- **不適合**：奢華旅宿的留白和大圖需要大量高品質攝影；本案素材還沒到位的話，留白會變空洞。

### 1-8 Co-Active Training Institute（CTI）— https://coactive.com
- **處理方式**：教練培訓機構。首頁把證照路徑畫成**編號三步驟**（Foundations → Ignite＋CAP 證照 → Deepen＋CPCC 證照），每步一個「Explore the course」。課程與價格用卡片，另有組合價卡。FAQ 用條列說明「上完哪幾階拿到哪個證照」。導覽依對象分組（以教練為職業／組織內／領導力）。
- **可借**：**把希塔療癒「基礎 → 進階 → 挖掘」畫成有編號的階梯**，每階標出完成後得到的認證；三種靈氣也可以並排成另一組。這是本案證照培訓頁最直接的參考。
- **不適合**：個別課程頁的網址我試的那個打不開（404），所以**沒看到它的課程詳細頁怎麼排**，這部分不確定。

### 1-9 Mindvalley — https://www.mindvalley.com
- **處理方式**：一百多個課程，只用六條「Pathway」分組。每條 Pathway 有主視覺、短描述、三個重點、課程卡格狀排列。頁面沒有搜尋或篩選，主要 CTA 是「Find Your Pathway」。
- **可借**：課程很多時，用少數幾條「路徑」分組比篩選器更好懂。
- **不適合**：電商式的大量卡片與銷售語氣，跟「溫暖而專業」不合；本案課程量也不需要這種密度。

### 1-10 zen place（日本）— https://www.zenplace.co.jp
- **處理方式**：日本的瑜伽／皮拉提斯品牌，有學員課程也有師資培訓。**消費者課程和師資認證完全分流**：認證放在頁尾「学ぶ」群組，不跟一般課程混。另有「依困擾」的主題頁（疲勞、睡眠、腰痛、心理健康…），首頁只放摘要，點進去才是詳細。首頁是從理念 → 講師 → 依困擾 → 找教室 → 內容 一路往下疊的 hub。
- **可借**：「依困擾／需求」進入服務（本案已有「記住選擇」的 need 機制，可以呼應）；療癒服務與證照培訓兩條動線分開。
- **不適合**：連鎖教室的地區查詢、量測遊戲等功能本案用不到。

### 1-11 茶籽堂（台灣）— https://www.chatzutang.com
- **處理方式**：不是身心靈品牌，但它是台灣保養品牌裡把「品牌故事＋長內容」處理得比較乾淨的例子：每條產品線都有「指南頁」，主題區先一張短介紹 banner＋「探索更多」，再接產品卡；長篇內容（指南、部落格）以縮圖＋標題的預告卡出現，點進專區才讀全文。
- **可借**：「主題 banner → 卡片 → 專區全文」三層，適合本案的部落格與資源頁。
- **不適合**：電商結構（幣別、購物車）本案不需要。

---

## 2. 得獎或高評價的捲動敘事網站（6 個）

> 動畫手法來自得獎頁標籤或製作說明（Codrops 等），我無法用工具實際看到動畫。

### 2-1 Maxima Therapy — https://maximatherapy.com
- **評價**：Awwwards Site of the Day（得獎頁日期顯示 2026-04-07，搜尋結果裡有幾個日期不一致，以 Awwwards 頁面為準）；Communication Arts Webpicks；GSAP showcase。設計 KOKI-KIKO。
- **性質**：為神經多樣性族群媒合治療師的機構，刻意避免冷冰冰的醫療感。
- **手法**（Codrops 製作文：https://tympanus.net/codrops/2026/04/06/building-the-maxima-therapy-website-react-gsap-and-dabbling-with-ai/）：
  - 首頁用一個可以拖曳旋轉的**轉盤**切換四個主要方案，每一格有自己的 SVG／Lottie 小互動
  - Lenis 平滑捲動與 GSAP ticker 同步；ScrollTrigger 做 scrub 視差、文字與圖片 reveal
  - 效能：畫面外的區塊不啟用互動、遮罩改成 clip-path、`useGSAP` 自動清理
- **怎麼套用**：「轉盤切換方案」的概念可以對應**金翼羅盤**：服務總覽用羅盤的方位當入口，轉到哪一項就顯示那一項的原文標題。課程頁的三階也可以用同一個裝置。要注意它是首頁的探索裝置，不是拿來讀長文的。

### 2-2 Diamond Rose Sanctuary — https://diamondrosesanctuary.com
- **評價**：CSS Design Awards Site of the Day＋Special Kudos；Awwwards Honorable Mention（https://webflow.com/made-in-webflow/website/diamond-rose-sanctuary）。
- **手法標籤**：GSAP、Webflow、scroll animation、video background、typography。Awwwards 收錄其「Layered Scroll Interaction」（https://www.awwwards.com/inspiration/layered-scroll-animation-diamond-rose-sanctuary）。
- **版面**：呼吸工作與靜修空間。全螢幕影片 hero＋「Scroll to explore」→ 短使命 → 空間介紹 → 四個帶箭頭的項目（圖文並排）→ **兩張結構完全相同的靜修卡**（照片、標題、短描述、日期、費用、Details／Register 兩個按鈕）。
- **怎麼套用**：課程卡「同一格式、日期與費用固定在同一位置」，讓兩三門課可以直接對照；層疊捲動適合放在詳細頁開場，不放在方案表上。

### 2-3 TrueKind Skincare — https://truekindskincare.com
- **評價**：Awwwards Site of the Day＋Developer Award、FWA of the Day、CSSDA Website of the Day、GSAP Site of the Day（Codrops 說明：https://tympanus.net/codrops/2025/06/25/designing-truekind-a-skincare-brands-journey-through-moodboards-motion-and-meaning/）。
- **手法**：Lenis 平滑捲動、SplitText 文字 reveal、分層 reveal、區段轉場；**頁面轉場：產品背景色擴張成全螢幕再換頁**；DrawSVG 線條描繪的微互動。
- **怎麼套用**：(1)「卡片顏色擴張成整頁」的轉場，可以用在「服務卡 → 服務詳細頁」，讓列表到詳細頁有連續感；(2) DrawSVG 描繪金色線條，很適合金翼羅盤的線稿逐筆畫出。

### 2-4 Vibrant Wellness — https://vibrant.noomoagency.com
- **評價**：Awwwards Site of the Day（2026-02-20），Noomo Agency（https://www.awwwards.com/sites/vibrant-wellness）。
- **手法標籤**：WebGL、Three.js、GSAP、Storytelling、Data Visualization、Unusual Navigation；**3D 人體導覽**，點身體部位切換腸道、荷爾蒙、心血管、神經等分類。
- **怎麼套用**：「用一個圖形當分類導覽」的想法跟 2-1 相同，可以用羅盤或雙翼當服務分類的圖像導覽。3D 成本高，本案用 2D SVG 版本即可。
- **不適合**：整站是「Start Experience」式的體驗，需要點按才能看到內容，對要讀方案、FAQ 的人太慢。

### 2-5 Horeca（行銷代理商，借技術不借風格）— https://www.horeca-social.com/en
- **評價**：Codrops 製作說明（https://tympanus.net/codrops/2026/06/10/building-horeca-advanced-motion-design-in-webflow-without-the-performance-trade-offs/），**文中沒有提到得獎**。
- **為什麼列**：它的手法清單剛好是本案詳細頁會用到的：
  - **卡片堆疊**：大卡片在視窗頂端疊起來，CSS sticky 負責釘住，GSAP 只負責旋轉、縮放、淡出
  - **手風琴標題黏在視窗底部**，展開後隨時可以收起
  - 放大文字區用 CSS sticky＋一個 ScrollTrigger 控制
  - 效能做法：手機關掉 Lenis 用原生捲動、能用 CSS sticky 就不用 GSAP pin、只用 transform 縮放、為 App 內建瀏覽器（例如 LINE）準備 CSS 退路
- **怎麼套用**：「方案卡堆疊」很適合服務頁的多個方案；「手風琴標題黏住」對應 FAQ／注意事項。**LINE 內建瀏覽器的退路**對本案特別重要，因為很多訪客會從官方 LINE 點進來。

### 2-6 Renée Crown Wellness Institute「Science & Love」— https://crowninstitute.colorado.edu/science-love
- **評價**：Awwwards 收錄為 inspiration（Studio_DAD，標籤 scroll／storytelling／parallax，https://www.awwwards.com/inspiration/science-love-storytelling-page-the-renee-crown-wellness-institute）。**頁面沒寫得到哪個獎**，只能算高評價收錄。
- **版面**：一頁長捲動，章節很清楚：開場問題 → 轉折（一個單字自成一行當節拍）→ 五六個原則各配一張圖 → 引言 → 六位參與者的檔案（前後切換）→ 結尾。
- **怎麼套用**：這是「長文不拆頁也能讀」的例子：靠章節節奏、圖文交替和單句節拍。適合「關於／品牌理念」或文齡老師故事頁，用文案集裡本來就有的段落切章節。

---

## 3. 長內容服務頁的版面模式：研究根據

| 模式 | 研究怎麼說 | 對本案的意思 | 出處 |
| --- | --- | --- | --- |
| **長頁＋sticky 側欄目錄** | Baymard：桌機建議「展開的區段＋sticky 目錄」，最符合使用者往下捲找內容的習慣，目錄讓章節連結一直看得到。NN/g：側欄目錄適合 sticky，並標出目前所在章節；放在內文裡的目錄不要 sticky，以免被誤認成全站導覽。目錄能提高頁面下方內容被看到的機會，也讓每段有自己的網址可分享。手機上可收合的 sticky 目錄在測試中常被忽略。 | 服務／課程詳細頁桌機版的首選骨架。手機版改成頁首的內文目錄或收合區段。 | Baymard https://baymard.com/blog/avoid-horizontal-tabs ；NN/g Wang & Brown 2023 https://www.nngroup.com/articles/table-of-contents/ |
| **水平 tabs** | Baymard：產品頁核心內容放在水平 tabs 裡，受測者一再漏看；仍有 29% 網站在用。tabs 適合用在**某一區段裡的子項切換**，手機只放 2–3 個。NN/g：使用者需要跨 tab 比較時不要用；重要內容不要放在非預設 tab；標籤 1–2 個詞。 | 不要用 tabs 切「方案／見證／FAQ／注意事項」這種大區段。可以用在「方案表裡切換方案」這種同格式的子項（像 SHA 的地點 tabs）。 | 同上 Baymard；NN/g Sunwall 2024 https://www.nngroup.com/articles/tabs-used-right/ |
| **手風琴** | NN/g（桌機，2023）：適合使用者只需要少數幾段、各段互相獨立（例如 FAQ）；不適合使用者需要讀大部分內容、或是需要連續閱讀的敘事。要允許同時展開多段、提供「全部展開」、重要資訊不要藏起來。NN/g（手機，2015）：手機上非常有用；展開時頁面不要跳；標題可以 sticky，方便長段落中途收起。 | FAQ、注意事項、退費規則適合收合。「這個服務是什麼／適合誰」這種多數人都要讀的段落不要收。 | https://www.nngroup.com/articles/accordions-on-desktop/ ；https://www.nngroup.com/articles/mobile-accordions/ |
| **比較表** | NN/g（2024）：適合少量選項（約 5 個以內）、要同時比較多個屬性，例如方案、會員等級、學費。固定少量選項用靜態表；欄是選項、列是屬性；欄標題 sticky；可以只顯示差異列；手機大約只能比 2 個，或改成 tabs／列表。 | 希塔三階、三種靈氣、一對一療癒的方案，都符合「少量固定選項」。手機版改成選擇器（選一個看一個）或兩欄。 | Moran & Dykes 2024 https://www.nngroup.com/articles/comparison-tables/ |
| **卡片** | NN/g（2016）：適合瀏覽、混合型內容、當作通往詳細頁的入口；不適合要比較、要排序、要掃描特定屬性（例如價格）的情境，這時列表比較好。 | 服務總覽、部落格用卡片；課程比較不要只靠卡片，要搭比較表或統一格式的列表。 | Laubheimer 2016 https://www.nngroup.com/articles/cards-component/ |
| **漸進揭露** | NN/g（2006）：先給最常用的，進階的放第二層；**兩層最好，三層以上容易迷路**；分步揭露適合彼此獨立的步驟。 | 全站原則：總覽 → 詳細頁，詳細頁內最多再一層收合。不要「卡片 → 詳細頁 → tab → 手風琴」疊四層。 | Nielsen 2006 https://www.nngroup.com/articles/progressive-disclosure/ |
| **標題要撐得起掃讀** | NN/g「千層蛋糕式」掃讀（2019）：長頁上使用者主要看標題，標題暗示相關時才讀內文。標題要醒目且一致、跟所屬內文的距離比跟上一段近、關鍵詞放前面。 | 文案不能改，但**版面可以決定哪一句原文當標題**、標題的層級與間距。這是本案最有槓桿的地方。 | Pernice 2019 https://www.nngroup.com/articles/layer-cake-pattern-scanning/ |
| **注意力分布** | NN/g（2018 眼動）：57% 的觀看時間在第一個畫面，74% 在前兩個畫面，再往下快速遞減。 | 詳細頁第一、二個畫面要放「這是什麼、多少錢／多久、怎麼報名」。長段落往下放。 | https://www.nngroup.com/articles/scrolling-and-attention/ |
| **Scrolljacking（改寫捲動速度或方向）** | NN/g（2023）：多數受測者感到迷失；以為頁面壞了或已經結束；**捲動被改寫＋要讀文字的組合問題最大**；建議只在有明確目的時用、穿插正常捲動、不要垂直手勢觸發水平移動、手機盡量不用、保留 sticky 導覽當出口。 | 首頁故事舞台已經用了 pin；詳細頁的方案、價格、FAQ 一律走正常捲動。動畫只放在開場和章節之間。 | Paul 2023 https://www.nngroup.com/articles/scrolljacking-101/ |
| **水平捲動** | NN/g（2014）：桌機使用者沒有接受水平捲動，容易漏看；要顯示還剩多少、提供可點的箭頭；重要內容不要放在水平區。 | 見證輪播可以水平，但要有數量指示和箭頭；方案不要放水平捲動。 | Sherwin 2014 https://www.nngroup.com/articles/horizontal-scrolling/ |
| **Sticky 頁首／固定列** | NN/g（2021）：只有在使用者常常需要時才值得；越小越好；往上捲才出現的半固定頁首適合手機，滑入約 300–400ms；背景要不透明。 | 單一 CTA 固定列要夠細、背景不透明。 | Laubheimer 2021 https://www.nngroup.com/articles/sticky-headers/ |
| **減少動態偏好** | WCAG 2.3.3（AAA）：互動觸發的非必要動畫要能關掉；視差屬於常見的非必要動畫；`prefers-reduced-motion` 是符合的做法之一。 | 三個方向都要有減少動態版本（本案首頁應該已經有，詳細頁要比照）。 | https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html |

**找不到可靠根據的兩項，照實說：**
- **Bento grid**：沒有找到 NN/g 或 Baymard 的研究，只有設計部落格與教學文。它是視覺趨勢，對閱讀或轉換的影響我不確定。依 NN/g 卡片研究推論（這是我的推論）：bento 格子大小不一，不適合拿來比較方案，比較適合首頁或總覽的「混合內容入口」。
- **單一 CTA 固定列**：沒有找到 Baymard 原始研究。網路上有廠商頁面引用「Baymard 2025、轉換提升 7.9%」，但沒附原始連結，**我無法查證，不建議引用**。可依據的只有 NN/g sticky 頁首的一般原則（上一列）。

---

## 4. 三個整體方向（彼此差異刻意拉大，供你判斷）

### 方向 A：「金色學苑手冊」：一套章節骨架貫穿全站，安靜、好查
- **一句話**：每一頁都像同一本精裝手冊的一章，桌機左側一條金色目錄跟著走，所有服務／課程詳細頁用同一個章節順序，動畫降到最少。
- **骨架**：總覽頁（統一格式的卡片，只放原文標題＋數字）→ 詳細頁（長頁＋sticky 側欄目錄；第一、二屏放「是什麼／費用時長／怎麼報名」；方案用比較表；FAQ、注意事項收合）。
- **代表參考**：Aman Wellness（分層順序與統一卡片格式）、Kamalaya（主題＋目標雙入口；同時也是「不收合會多長」的反例）、SHA（方案選擇器）；研究根據 Baymard 長頁＋sticky 目錄、NN/g 目錄與比較表。
- **優點**：最貼研究結論、最容易做到全站一致、對 LINE 內建瀏覽器最安全。
- **代價**：最不「金光閃閃」，靠字體、金線、留白撐質感；跟首頁的故事舞台會有落差。

### 方向 B：「豐盛之路」：用需求和證照階梯組織全站
- **一句話**：整站從「你現在需要什麼」出發，療癒服務依需求分流，證照培訓畫成一條有編號的金色階梯（希塔 基礎 → 進階 → 挖掘；三種靈氣並排），每個詳細頁都標出你在路徑上的位置和下一步。
- **骨架**：首頁故事之後接「需求入口」（呼應既有 need 機制）→ 服務／課程頁頂部是路徑圖 → 詳細頁有進度條式的章節指示與「上一階／下一階」→ 課程之間用比較表看差異。
- **代表參考**：Co-Active Training Institute（編號三步驟＋各階證照）、Mindvalley（少數幾條路徑分組）、zen place（依困擾進入；消費者與師資分流）、Kripalu（服務與培訓學校分開、新手指南）。
- **優點**：直接回應「有很多服務和課程，不知道從哪裡開始」；跟 PLN-006 的 JourneyNext 方向一致。
- **代價**：需求分類必須來自文案集原文，不能自己命名；如果文案集沒有現成的需求分類詞，這個方向的入口層會缺字，要列為待客戶提供。

### 方向 C：「羅盤舞台」：把首頁的捲動故事延伸成全站語言
- **一句話**：金翼羅盤成為全站的導覽裝置，服務總覽轉羅盤選項目，詳細頁開場是一段短的釘住章節（金線描繪、原文標題逐行出現、方案卡堆疊），卡片點進詳細頁時用顏色擴張轉場，但價格、FAQ、注意事項回到正常捲動。
- **骨架**：服務／課程總覽 = 羅盤或雙翼的圖像導覽 → 卡片擴張轉場進詳細頁 → 開場 1 段釘住章節 → 正常捲動的資訊區（方案卡堆疊、黏住標題的手風琴）→ 細的固定 CTA 列。
- **代表參考**：Maxima Therapy（轉盤切換方案）、Vibrant Wellness（圖形當分類導覽）、TrueKind（擴張轉場、DrawSVG 線條、SplitText）、Horeca（sticky 卡片堆疊、黏住的手風琴標題、LINE 等 App 內建瀏覽器的退路）、Diamond Rose Sanctuary（層疊捲動＋格式一致的課程卡）。
- **優點**：最「金光閃閃」、跟首頁故事舞台最連貫、品牌辨識度最高。
- **代價**：最容易踩到 NN/g scrolljacking 的問題，要嚴格把動畫限制在開場和章節之間；效能和減少動態版本的工作量最大；手機與 LINE 內建瀏覽器要另外做簡化版本。

（三個方向的元件可以混用，例如 A 的詳細頁骨架＋C 的總覽導覽。上面刻意分開寫，是為了讓差異看得清楚。）

---

## 未列入（打不開或無法確認）
- ThetaHealing 官方 https://www.thetahealing.com：WebFetch 回 403，沒看到內容。
- Six Senses、Aesop、Gabby Bernstein：WebFetch 回 403。
- Ma Retreat（Webflow 展示說有 pinned horizontal scroll、stacking cards）：展示頁 404，找不到正式網址。
- Aiyanna（Awwwards Honorable Mention 2025-04-07）：網址已無法解析。
- 台灣的希塔／靈氣教學機構：搜尋結果多為個人部落格、LINE 官方帳號頁，沒有找到結構完整、可當設計參考的官網。
- Co-Active 個別課程頁：猜的網址 404，沒看到課程詳細頁怎麼排。
