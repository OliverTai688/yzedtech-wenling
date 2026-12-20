"""產生 e-gpt-image-prompts-v3.md：抽象能量（氣場／漸層／墨水／流體）版，可整份貼給 GPT 一次更新。"""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])

LIGHT = ("Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. "
         "Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; "
         "fine analog film grain; soft edges with no hard outlines.")
DARK = ("Background: a seamless deep night backdrop (#14110D), almost black, with a faint warm vignette. "
        "Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; "
        "fine analog film grain; soft edges with no hard outlines.")
SERIES = ("Series signature: one thin, delicate thread of champagne gold light runs through the energy body. "
          "The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail.")
NEG = ("Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, "
       "NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, "
       "NO 3D render, NO CGI gloss, NO illustration.")
USE = "Use: hero image for a premium wellness and education brand website, calm, high-end, editorial."


def prompt(form, colors, ratio, dark=False):
    return " ".join([DARK if dark else LIGHT,
                     f"Subject: {form}",
                     f"Colour palette: {colors}",
                     SERIES, NEG, USE, f"Aspect ratio {ratio}."])


# (id, 中文名, 比例, 尺寸, 依據（原文關鍵字）, 顏色, 形態（中文）, form(en), colors(en), dark)
M = [
 ("E-M01", "心靈引渡人｜一對一深層能量療癒", "4:3", "1600×1200",
  "「胸口悶脹」「深海重塑」「微光啟航」", "深海藍 → 暖金",
  "底部一團濃密深藍的結慢慢鬆開，化成一道被引導的流，往上轉亮",
  "a dense knot of deep sea-blue ink at the bottom slowly loosening and unwinding into one single guided stream that rises, curves gently and turns luminous warm gold at the top.",
  "deep sea blue, midnight blue, warm gold, ivory light.", False),
 ("E-M02", "靈性解讀與能量療癒｜一對一專屬諮詢", "4:3", "1600×1200",
  "「頻率校準」「重新點亮前行的光芒」「五大能量感知系統」", "清透天藍、銀 → 金色中心",
  "五層柔和的同心光暈正在對齊，中心一點清楚的金光",
  "five soft concentric halos of tinted water gently settling into alignment around one clear bright golden centre, like a frequency being tuned into focus.",
  "clear sky blue, pale silver, soft white, a bright golden centre.", False),
 ("E-M03", "靈性按摩｜全域氣場修護與脈輪清理", "4:3", "1600×1200",
  "「排濁」「情緒濁氣」「注入高頻滋養光」", "煙灰褐 → 珍珠白、淡金",
  "一道直立的光柱，周圍混濁的灰褐色霧被往外洗開，柱內變得清透",
  "a vertical column of clear light in the centre while murky smoky-taupe clouds of ink are being washed outward and away from it, leaving the column clean, pearly and softly glowing.",
  "smoky taupe, muddy grey-brown being cleared into pearl white and pale gold.", False),
 ("E-M04", "人生推進器｜梯次型團體遠距能量調頻", "4:3", "1600×1200",
  "「金銀紫火焰」「七維高頻光塔」「擴大療癒」", "紫、銀、金",
  "火焰般往上盤旋的流體，一層層疊成塔狀",
  "a flame-like column of fluid pigment spiralling upward in seven soft stacked layers, like a tower of rising flame made of ink and light, strong upward momentum.",
  "deep violet, silver, gold flame tones; the violet stays elegant and smoky, never neon.", False),
 ("E-M05", "遠距煙供祈福儀式", "4:3", "1600×1200",
  "「裊裊香煙所到之處，祝福也能到達」「天然陽性降真香材」", "琥珀、檀木褐 → 奶油白",
  "真實的香煙一縷縷往上捲，半透明、多層",
  "real wisps of fragrant smoke curling and rising in several translucent layers, slow and graceful, dissolving into light at the top.",
  "warm amber, sandalwood brown, honey, fading into cream white.", False),
 ("E-M06", "五行香水供奉（佛前加持版）", "4:3", "1600×1200",
  "「五行香氛配比」「把願望寫進純淨香氣裡」", "五行：鼠尾草綠（木）、朱紅（火）、赭黃（土）、銀白（金）、墨藍（水），都壓低彩度",
  "五滴不同顏色的墨落入水中，各自擴散，在中央交融成一團像香氣的柔霧",
  "five drops of differently coloured ink falling into water from five directions, each blooming outward, then meeting and blending in the centre into one soft perfumed haze.",
  "muted five elements: sage green, vermilion, ochre, silver white, ink blue-black; all desaturated and harmonious.", False),
 ("E-M07", "豐盛靈氣｜全方位能量調頻與願望顯化", "4:3", "1600×1200",
  "「8 大高頻靈氣」「豐盛的超級磁鐵」「順流豐盛動能」", "蜂蜜金、琥珀、暖白",
  "八道柔和的流從四周匯向中心，聚成一朵發光的金色花",
  "eight soft streams of glowing pigment flowing in from all around and converging into a radiant blooming centre, like a magnet gathering abundance.",
  "honey gold, amber, saffron, warm white glow.", False),
 ("E-M08", "希塔療癒 基礎 DNA 課程", "4:3", "1600×1200",
  "「θ 波（Theta 4–7 Hz）」「重新看見內在的光」", "暮色靛藍、青 → 柔白光",
  "幾條平緩、慢速的正弦波光帶層層疊起，中心透出白光",
  "several smooth, slow sine-wave ribbons of light and ink layered on top of each other, calm and rhythmic, with a soft white light glowing from within.",
  "twilight indigo, deep teal, soft white glow.", False),
 ("E-M09", "希塔療癒 進階 DNA 課程", "4:3", "1600×1200",
  "「第七界造物源頭」「上千條感覺下載」「透石膏水晶」", "白、冰銀、淡藍",
  "無數細緻的發光絲線從上方灑落，匯入一團清透如水晶的形體",
  "a shower of countless fine luminous filaments descending from the top of the frame and pouring into one clear, crystal-like translucent form, like downloads of light.",
  "white, icy silver, pale blue, selenite translucency.", False),
 ("E-M10", "希塔療癒 深度信念挖掘班", "4:3", "1600×1200",
  "「挖出深埋的根」「冰山底層的盲點」「煙霧彈」", "深褐、炭灰層層往下 → 底部一點金",
  "一縷墨往深處沉，穿過一層層霧，在最底部碰到一顆發光的金色種子",
  "a plume of ink sinking downward through several layered strata of haze, reaching a single small glowing golden seed at the very bottom; strong sense of depth.",
  "deep umber, charcoal, smoky brown layers, one luminous gold point at the bottom.", False),
 ("E-M11", "金錢靈氣療癒師與導師授證課程", "4:3", "1600×1200",
  "「從清理匱乏到建立穩定現金流」「高頻豐盛練習」", "液態金、古銅、深棕",
  "一股濃稠的液態金穩定地繞成一個循環，持續流動",
  "a steady current of molten liquid gold circulating in a smooth continuous loop, rich and dense, like a stable flow that keeps returning.",
  "liquid gold, bronze, copper, deep brown shadows.", False),
 ("E-M12", "愛情靈氣證照課程（鬱金香熱情靈氣導師班）", "4:3", "1600×1200",
  "「鬱金香熱情靈氣」「修復心輪」「溫暖柔和的幸福發光體」", "珊瑚紅、玫瑰木、蜜桃（不要粉嫩）",
  "兩股溫暖的流互相纏繞，綻開成一朵像鬱金香的光",
  "two warm currents of ink intertwining and opening together into a soft tulip-shaped bloom of light, tender and glowing.",
  "coral red, rosewood, warm peach, gold; rich and warm, never pastel pink.", False),
 ("E-M13", "人魚靈氣證照課程", "4:3", "1600×1200",
  "「喚醒深海極致魅力」「臍輪（第二脈輪）療癒」「海洋的浪漫、靈動」", "深海青綠、湖水藍、暖橘光、珍珠光澤",
  "像魚鰭一樣起伏的流體薄紗，在深水中擺動，中心有一團暖橘色的光",
  "undulating veils of fluid pigment waving like fins in deep water, with a pearlescent iridescent sheen and a warm orange glow at the centre.",
  "deep teal, aqua, pearlescent white, a warm orange core.", False),
 ("E-M14", "能量身心靈主題工作坊", "4:3", "1600×1200",
  "「生活工具箱」「能量風水」「生命順流通道」", "大地色：赭黃、鼠尾草、陶土、石板灰",
  "幾團不同顏色的小雲各自飄來，在中央排成一個平衡的圓",
  "several small clouds of different earthy colours drifting in and arranging themselves into one balanced, harmonious circle, playful yet orderly.",
  "ochre, sage, terracotta clay, slate grey, a touch of gold.", False),
 ("E-M15", "即將推出（直覺力培訓）", "4:3", "1600×1200",
  "「即將推出」（暗版，和其他 14 張區隔）", "夜藍、靛 + 一點銀光",
  "深暗中只露出一部分的淡淡光暈，像剛要浮現",
  "a faint halo just beginning to emerge out of deep darkness, only partly revealed, mysterious and quiet.",
  "night blue, indigo, a small silver glow.", True),
]

F = [
 ("E-F01", "服務第 2 章開場（原理）", "21:9", "2520×1080",
  "原理章的冰山與水面下", "銀藍 → 水面下的金",
  "一條平靜的水平分界線，線下是一層層發光的氣場",
  "a calm horizontal boundary across the frame like a still water surface; beneath it, layered glowing aura clouds spread wide and deep. Panoramic, very wide, generous empty space above.",
  "silver blue, soft grey above; layered gold and warm light below.", False),
 ("E-F02", "服務第 4 章開場（步驟）", "21:9", "2520×1080",
  "四個步驟由左到右推進", "暖金 → 象牙白",
  "一道光流由左往右穿過畫面，途中有四次柔和的脈動",
  "one stream of luminous pigment travelling from left to right across the frame, gently pulsing four times along the way, each pulse a little brighter. Panoramic, very wide.",
  "warm gold, champagne, ivory.", False),
 ("E-F11", "課程第 3 章開場（θ 波）", "21:9", "2520×1080",
  "θ 波 4–7 Hz", "暮色靛藍、青、柔白",
  "橫跨整個畫面的平緩正弦波光帶",
  "long smooth sine-wave ribbons of light and ink stretching across the entire width of the frame, slow and hypnotic. Panoramic, very wide.",
  "twilight indigo, deep teal, soft white glow.", False),
]

I = [
 ("E-I01", "困擾（配：重點句與適合對象）", "4:5", "1200×1500",
  "重點句與適合對象講的是卡住、原地打轉", "混濁灰、暗褐",
  "一團混濁的墨在原地打轉、纏成結，走不出去",
  "a murky tangle of grey ink circling in place, knotted and stagnant, unable to flow outward.",
  "murky grey, dull brown, muted slate.", False),
 ("E-I02", "轉變（配：三大核心轉變）", "4:5", "1200×1500",
  "三大核心轉變", "灰 → 三道暖光",
  "同一團結鬆開，分成三道往上的亮流",
  "the same tangled knot of ink unfurling and opening into three bright streams flowing upward and outward, a clear sense of release.",
  "grey at the bottom transforming into warm gold, ivory and soft sky blue streams.", False),
 ("E-I03", "交付保障（配：交付保障）", "4:5", "1200×1500",
  "交付保障", "銀、淡金",
  "一團柔和的氣場被一圈細細的光環穩穩包住",
  "a soft aura cloud held calmly inside one thin, clean circular ring of light, contained, safe and protected.",
  "silver, pale gold, soft white.", False),
 ("E-I04", "行前準備（配：行前準備）", "4:5", "1200×1500",
  "行前準備：安靜、不被打擾的空間", "黎明的淡米、淡藍",
  "非常安靜，細小的粒子在靜水中慢慢沉澱，畫面大多留白",
  "very still water where fine particles of pigment slowly settle downward, almost motionless, mostly empty space, deep calm.",
  "dawn beige, pale blue, soft ivory.", False),
 ("E-I11", "從業者（配：身心靈從業者升級通道）", "4:5", "1200×1500",
  "身心靈從業者升級通道", "古銅、金",
  "一道主流向外分出許多支流，向四周延伸",
  "one main stream of glowing pigment branching out into many smaller streams that reach outward in every direction, like a practice growing.",
  "copper, bronze, gold, warm white.", False),
 ("E-I18", "先行體驗（配：先行體驗通道）", "4:5", "1200×1500",
  "先行體驗通道（暗版）", "夜色 + 暖金",
  "暗處裡一點暖光剛擴散開來，像第一次點亮",
  "a small warm glow in the darkness just beginning to expand outward, like a first spark of light inviting you closer.",
  "deep night, warm gold, amber.", True),
]

ALL = M + F + I
assert len(ALL) == 24

L = []
w = L.append
w("# 提案 E GPT 生圖提示詞（第三版：抽象能量，一次更新）")
w("")
w("> Supersedes: [`e-gpt-image-prompts-v2.md`](./e-gpt-image-prompts-v2.md)（人物情境版，使用者 2026-12-20 決定改走抽象能量）。對應 RES-007 §9.4。")
w("> **用法：整份貼給 GPT（或能存檔的 Codex／image_gen 代理），它會照順序一次重生 24 張並覆蓋舊檔。**")
w("")
w("## 方向")
w("")
w("- 每個商品一張「能量簽名」：氣場、漸層、墨水、流體都可以用。**顏色和流動形態都依該商品原文的關鍵字決定**，所以每張都不一樣。")
w("- 系列感靠固定的四件事：同一個象牙白背景、同一種墨水＋氣場的媒材、同樣的底片顆粒、每張都有一條細細的香檳金光線。")
w("- 不放人、不放物件、不放文字。「買到什麼」交給購買框的價格、時長與進行方式說明。")
w("- 網站介面的配色不變（金色為主、少量銀色）；只有圖片可以用各自的顏色。依文案集視覺註記「不要粉粉的」，愛情靈氣用珊瑚紅與玫瑰木，不用粉嫩色。")
w("")
w("---")
w("")
w("## 給 GPT 的任務（從這裡開始整段貼）")
w("")
w("```text")
w("請依下面的清單，為「豐盛之翼學苑」官網重新生成 24 張抽象能量圖片，取代上一批同編號的圖片。")
w("")
w("工作方式：")
w("1. 先生成 E-M07（定調圖）。它是整個系列的風格參考。")
w("2. 之後每一張都把 E-M07 當作參考圖，並在提示詞前加一句：")
w("   \"Image 1 is the style reference: match its backdrop, film grain, lighting and level of detail. Change only the subject and the colour palette.\"")
w("3. 依清單順序逐張生成，每張完全使用該張的提示詞，不要改寫、不要合併。")
w("4. 每張都檢查：畫面不能有任何文字、數字、符號、Logo、人物、物件；有就重生。")
w("5. 15 張商品主圖（E-M01～E-M15）要彼此一眼看得出不同：顏色或形態太像的就重生。")
w("")
w("輸出規格（如果你能寫檔案）：")
w("- 原圖存到 output/imagegen/site-v3/originals/<編號>.png")
w("- 網站用圖存到 public/images/site-v3/<編號>.webp，覆蓋同名舊檔；WebP 品質 86、單張 ≤ 400 KB")
w("- 尺寸：4:3 → 1600×1200；21:9 → 2520×1080；4:5 → 1200×1500（先用最接近的比例生成，再置中裁切）")
w("- 不要動 E-F12.webp、E-I14.webp（保留）；不要生成 E-I12（只用老師的真實照片）")
w("- 完成後更新 public/images/site-v3/manifest.json（count、totalBytes、maxBytes、每張的 bytes／sha256／原圖尺寸）")
w("  與 public/images/site-v3/prompts.json（source 改成本檔路徑、date 改成生成日期、每張的 prompt 換成本檔的提示詞）")
w("")
w("如果你不能寫檔案：每張生成後，以編號作為圖片名稱回覆，最後列出 24 個編號確認都完成。")
w("```")
w("")
w("## 總覽（24 張）")
w("")
w("| 編號 | 名稱 | 比例 | 顏色 | 流動形態 |")
w("| --- | --- | --- | --- | --- |")
for r in ALL:
    w(f"| {r[0]} | {r[1]} | {r[2]} | {r[5]} | {r[6]} |")
w("")
w("保留不重生：E-F12（小班教室）、E-I14（教材與證書，日後換實物照）。不用 GPT：E-I12（老師真實照片）。")
w("")


def section(title, rows):
    w(f"## {title}")
    w("")
    for (cid, name, ratio, size, basis, col, form_zh, form, colors, dark) in rows:
        w(f"### {cid} {name}")
        w("")
        w(f"- 比例／尺寸：{ratio}，{size}{'（暗版）' if dark else ''}")
        w(f"- 依據：{basis}")
        w(f"- 顏色：{col}")
        w(f"- 形態：{form_zh}")
        w("")
        w("```text")
        w(prompt(form, colors, ratio, dark))
        w("```")
        w("")


section("一、商品主圖（E-M01～M15）", M)
section("二、寬幅開場圖（E-F01、F02、F11）", F)
section("三、直式配圖（E-I01～I04、I11、I18）", I)

w("## 生完之後怎麼檢查")
w("")
w("1. **縮圖並排**：15 張主圖排成 5×3、每張縮到 300px 寬。每張都要能分辨，而且看得出是同一個系列（同背景、同顆粒、都有那條金線）。")
w("2. **放進設計稿看**：打開 `e-services.html`、`e-training.html` 和兩個詳細頁，確認圖放在白底頁面上不突兀、購買框的文字仍然是視線焦點。")
w("3. **沒有字、沒有人、沒有物件**：放大檢查邊角。")
w("4. **不要粉粉的**：E-M12 若偏粉嫩，加一句 \"deeper coral and rosewood, less pink\" 重生。")
OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print("ok", OUT)
