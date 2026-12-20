# 文案修改建議 docx 的前後對照截圖規格。before：原文標淡紅；after：建議文字標淡黃。
M = 'file:///private/tmp/claude-501/s/012959542033/scratchpad/v3/mocks'
B = 'https://booking.wenling.tw/activities'

OPEN_QA = "document.querySelectorAll('.e-qa details, details').forEach(d => d.open = true);"
FLOW_BEFORE = "document.querySelector('.e-route ol').style.cssText += ';outline:2px dashed #D9534F;outline-offset:6px;border-radius:8px';"
FLOW_AFTER = """(() => { const L = %s; document.querySelectorAll('.e-route')[0].querySelectorAll('li').forEach((li, i) => { li.style.position = 'relative'; const s = document.createElement('span'); s.textContent = L[i]; s.style.cssText = 'position:absolute;top:100%%;left:50%%;transform:translateX(-50%%);margin-top:6px;white-space:nowrap;font:500 12px/1.4 sans-serif;background:#FFEFA8;padding:1px 4px;border-radius:3px;color:#3a2a10'; li.appendChild(s); }); const ol = document.querySelector('.e-route ol'); ol.style.marginBottom = '26px'; })();"""

SHOTS = {
    # ── 第一部分：官網內文（文案集） ──
    'm-story': dict(url=f'{M}/e-course.html?static', w=1440, h=900, off=330, pre=OPEN_QA, pairs=[
        ['現實開始發生震撼的奇蹟顯化：', '生活開始一點一點轉向：'],
        ['負債百萬翻轉為年收數百萬', '從背負百萬負債，到全職做自己相信的事'],
        ['離開 9 年上班族生涯全職投入療癒，第 3 個月收入即超越過往薪資，首年收入突破百萬，隨後年年翻倍。',
         '離開 9 年的上班族生涯、全職投入療癒後，收入與生活重新站穩了腳步。我最想帶給你的不是數字，而是那個瞬間——發現「原來我值得」之後，路就開始打開。'],
        ['顯化契合度 90% 的靈魂伴侶', '在清單上寫下的人，真的走進了我的生活'],
        ['結訓半年內，精準吸引到符合清單九成條件的理想伴侶，建立穩定滋養的高品質親密關係。',
         '結訓半年內，我遇見了現在的伴侶，也第一次學會在親密關係裡被好好滋養。這份清單、這套方法，我想親手交給同樣在等待的你。']]),
    'm-ice': dict(url=f'{M}/e-service.html?static', w=1440, h=900, off=520, pre=OPEN_QA, pairs=[
        ['日常理智思考只佔表層的 5%，真正主導選擇、情緒反應與人際吸引力的，是深藏於底層 95% 的潛意識與能量狀態。',
         '我們每天想得到、說得出的，只是浮出水面的那一角；真正悄悄影響選擇、情緒反應與人際吸引力的，是水面下的潛意識與能量狀態。'],
        ['=5%', '水面上'], ['=95%', '水面下']]),
    'm-theta': dict(url=f'{M}/e-course.html?static', w=1440, h=900, off=330, pairs=[
        ['現代腦波科學證實，當大腦處於 θ 波（Theta 4–7 Hz） 狀態時，正是進入深度冥想、催眠與潛意識重塑的最佳頻率。',
         'θ 波（Theta，約 4–7 Hz）是每個人在入睡前、深度放鬆或冥想時都會經歷的腦波狀態。希塔療癒就是帶你停在這個安靜的狀態裡，和潛意識溫柔對話。'],
        ['（科學與靈性的完美結合）', '（在深度放鬆裡，與潛意識對話）'],
        ['跳過大腦 5% 的理智防衛機制，直接連線至掌管 95% 人生選擇的潛意識', '放下理智的層層防衛，直接連線到影響人生選擇的潛意識']]),
    'm-license': dict(url=f'{M}/e-course.html?static', w=1440, h=900, off=420, pairs=[
        ['（全球認可，完訓即具備合法收費接案執照）', '（全球認可，完訓即取得官方證書，可開始收費接案）']]),
    'm-faq-s': dict(url=f'{M}/e-service.html?static', w=1440, h=900, off=420, pre=OPEN_QA, pairs=[
        ['完全有效。', '沒關係，這很常見。']]),
    'm-faq-c': dict(url=f'{M}/e-course.html?static', w=1440, h=900, off=420, pre=OPEN_QA, pairs=[
        ['百分之百學得會！', '學得會的。']]),
    'm-flow': dict(url=f'{M}/e-service.html?static', w=1440, h=900, off=430, sel='.e-route', pairs=[],
                   before=FLOW_BEFORE, after=FLOW_AFTER % '["選擇方案","線上付款","私訊預約時段","專人確認"]'),
    'm-500': dict(url=f'{M}/e-service.html?static', w=1440, h=900, off=99999, pairs=[
        ['人次個案經驗與教學資歷', '人次個案經驗・培養 60+ 位療癒師']]),
    # ── 第二部分：商城預約頁 ──
    'b-bio': dict(url=f'{B}/life-direction', w=1280, h=900, off=330, pairs=[
        ['我曾經是完全的麻瓜。學習療癒 7 個月後離職，全職第 3 個月收入就超越上班族', '我曾經是完全的麻瓜。學習療癒 7 個月後，我離開上班族生活、全職投入療癒'],
        ['每年累積破百次個案經驗，陪伴客人走過感情、財富、事業的卡關', '累積 500 人次以上個案經驗，陪伴客人走過感情、財富、事業的卡關；也培養了 60 位以上療癒師'],
        ['自己也用同樣的方法，顯化出符合 90% 以上條件的靈魂伴侶', '我也用同樣的方法，遇見了現在的伴侶']]),
    'b-team': dict(url=f'{B}/chakra-cleaning', w=1280, h=900, off=300, pairs=[
        ['服務過500人次以上個案，教學落地重視實作，已培養60名以上療癒師', '累積 500 人次以上個案經驗，教學落地重視實作，已培養 60 位以上療癒師']]),
    'b-health': dict(url=f'{B}/chakra-cleaning', w=1280, h=900, off=260, pairs=[
        ['長期失眠改善：', '送給媽媽的祝福：'],
        ['女兒代媽媽預約後，媽媽長期失眠狀況獲得改善，胸口不適感消失。', '女兒為長期睡不好的媽媽預約，把這份療癒當作一份心意。'],
        ['能量調理後順利懷孕。', '為備孕中的夫妻送上祝福，陪伴這段等待的心情。'],
        ['原不願就醫的長輩，遠距處理後狀態穩定，願意規律用藥。', '也有人為不願就醫的長輩預約，希望他能更安心地接受家人的照顧。'],
        ['緊急支持：', '安全提醒：'],
        ['陪伴曾有自傷意念者，預約後整體氣場轉為正向穩定。', '如果你或身邊的人正處在危機中，請先撥打 1925 安心專線或就醫，能量療癒可以在之後作為陪伴。'],
        ['海底輪清理 × 快速成交：', '海底輪清理 × 事業流動：'],
        ['兩個月內進行兩次海底輪清理，兩次皆在 24 小時內有新個案主動上門並直接成交！', '個案分享：兩個月內做了兩次海底輪清理，之後都很快有新客戶主動上門。（個人經驗分享，感受因人而異）']]),
    'b-abund': dict(url=f'{B}/abundant-power', w=1280, h=900, off=200, pairs=[
        ['✨ 案例 A：豐盛不只是金錢！一對一療癒後，順利迎來期待已久的寶貝！', '✨ 案例 A：豐盛不只是金錢，也是心裡最深的願望'],
        ['有位個案長年備孕卡關，在進行完豐盛議題的潛意識挖掘與能量修復後，', '有位個案帶著多年求子的心願而來。我們一起整理了這些年的壓力與期待，讓她用更輕鬆的心情，迎接接下來的每一天。'],
        ['短短一個月內就喜獲懷孕的好消息！', ''],
        ['解讀準確度高達 90%！', '……']]),
    'b-soulmate': dict(url=f'{B}/soulmate-status', w=1280, h=900, off=260, pairs=[
        ['3 個月內，我就遇到了新對象', '3 個月內，我就遇到了新對象', {'w': 400}]], after_tail="(() => { const m = document.querySelector('mark.__m'); const q = m && m.closest('blockquote, p, li'); if (q) { const s = document.createElement('mark'); s.textContent = '（個人經驗分享，感受因人而異）'; s.style.cssText = 'background:#FFEFA8;padding:0 2px;border-radius:3px;font-weight:400'; q.appendChild(s); } })();"),
    'b-soul': dict(url=f'{B}/soul-healing', w=1280, h=900, off=260, pairs=[
        ['「半年內遇見靈魂伴侶」', '「我突然感覺整個人變完整了」'],
        ['愛情顯化個案', '心靈引渡人 個案回饋'],
        ['「隔天業績提升、三天後獲得升遷通知」', '「我有找到答案的感覺了」'],
        ['事業突破個案', '心靈引渡人 個案回饋']]),
    'b-forward': dict(url=f'{B}/life-forward', w=1280, h=900, off=260, pairs=[
        ['個案奇蹟回饋', '個案回饋'],
        ['「伴侶深層覺察多年未解議題，並睽違三年得到歐洲企業 Offer！」', '「伴侶深層覺察多年未解的議題。」'],
        ['「困擾許久的換季過敏，竟然得到明顯的改善。」', '']]),
}
