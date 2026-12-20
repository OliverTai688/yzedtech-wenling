# 提案 E GPT 生圖提示詞（第三版：抽象能量，一次更新）

> Supersedes: [`e-gpt-image-prompts-v2.md`](./e-gpt-image-prompts-v2.md)（人物情境版，使用者 2026-12-20 決定改走抽象能量）。對應 RES-007 §9.4。
> **用法：整份貼給 GPT（或能存檔的 Codex／image_gen 代理），它會照順序一次重生 24 張並覆蓋舊檔。**

## 方向

- 每個商品一張「能量簽名」：氣場、漸層、墨水、流體都可以用。**顏色和流動形態都依該商品原文的關鍵字決定**，所以每張都不一樣。
- 系列感靠固定的四件事：同一個象牙白背景、同一種墨水＋氣場的媒材、同樣的底片顆粒、每張都有一條細細的香檳金光線。
- 不放人、不放物件、不放文字。「買到什麼」交給購買框的價格、時長與進行方式說明。
- 網站介面的配色不變（金色為主、少量銀色）；只有圖片可以用各自的顏色。依文案集視覺註記「不要粉粉的」，愛情靈氣用珊瑚紅與玫瑰木，不用粉嫩色。

---

## 給 GPT 的任務（從這裡開始整段貼）

```text
請依下面的清單，為「豐盛之翼學苑」官網重新生成 24 張抽象能量圖片，取代上一批同編號的圖片。

工作方式：
1. 先生成 E-M07（定調圖）。它是整個系列的風格參考。
2. 之後每一張都把 E-M07 當作參考圖，並在提示詞前加一句：
   "Image 1 is the style reference: match its backdrop, film grain, lighting and level of detail. Change only the subject and the colour palette."
3. 依清單順序逐張生成，每張完全使用該張的提示詞，不要改寫、不要合併。
4. 每張都檢查：畫面不能有任何文字、數字、符號、Logo、人物、物件；有就重生。
5. 15 張商品主圖（E-M01～E-M15）要彼此一眼看得出不同：顏色或形態太像的就重生。

輸出規格（如果你能寫檔案）：
- 原圖存到 output/imagegen/site-v3/originals/<編號>.png
- 網站用圖存到 public/images/site-v3/<編號>.webp，覆蓋同名舊檔；WebP 品質 86、單張 ≤ 400 KB
- 尺寸：4:3 → 1600×1200；21:9 → 2520×1080；4:5 → 1200×1500（先用最接近的比例生成，再置中裁切）
- 不要動 E-F12.webp、E-I14.webp（保留）；不要生成 E-I12（只用老師的真實照片）
- 完成後更新 public/images/site-v3/manifest.json（count、totalBytes、maxBytes、每張的 bytes／sha256／原圖尺寸）
  與 public/images/site-v3/prompts.json（source 改成本檔路徑、date 改成生成日期、每張的 prompt 換成本檔的提示詞）

如果你不能寫檔案：每張生成後，以編號作為圖片名稱回覆，最後列出 24 個編號確認都完成。
```

## 總覽（24 張）

| 編號 | 名稱 | 比例 | 顏色 | 流動形態 |
| --- | --- | --- | --- | --- |
| E-M01 | 心靈引渡人｜一對一深層能量療癒 | 4:3 | 深海藍 → 暖金 | 底部一團濃密深藍的結慢慢鬆開，化成一道被引導的流，往上轉亮 |
| E-M02 | 靈性解讀與能量療癒｜一對一專屬諮詢 | 4:3 | 清透天藍、銀 → 金色中心 | 五層柔和的同心光暈正在對齊，中心一點清楚的金光 |
| E-M03 | 靈性按摩｜全域氣場修護與脈輪清理 | 4:3 | 煙灰褐 → 珍珠白、淡金 | 一道直立的光柱，周圍混濁的灰褐色霧被往外洗開，柱內變得清透 |
| E-M04 | 人生推進器｜梯次型團體遠距能量調頻 | 4:3 | 紫、銀、金 | 火焰般往上盤旋的流體，一層層疊成塔狀 |
| E-M05 | 遠距煙供祈福儀式 | 4:3 | 琥珀、檀木褐 → 奶油白 | 真實的香煙一縷縷往上捲，半透明、多層 |
| E-M06 | 五行香水供奉（佛前加持版） | 4:3 | 五行：鼠尾草綠（木）、朱紅（火）、赭黃（土）、銀白（金）、墨藍（水），都壓低彩度 | 五滴不同顏色的墨落入水中，各自擴散，在中央交融成一團像香氣的柔霧 |
| E-M07 | 豐盛靈氣｜全方位能量調頻與願望顯化 | 4:3 | 蜂蜜金、琥珀、暖白 | 八道柔和的流從四周匯向中心，聚成一朵發光的金色花 |
| E-M08 | 希塔療癒 基礎 DNA 課程 | 4:3 | 暮色靛藍、青 → 柔白光 | 幾條平緩、慢速的正弦波光帶層層疊起，中心透出白光 |
| E-M09 | 希塔療癒 進階 DNA 課程 | 4:3 | 白、冰銀、淡藍 | 無數細緻的發光絲線從上方灑落，匯入一團清透如水晶的形體 |
| E-M10 | 希塔療癒 深度信念挖掘班 | 4:3 | 深褐、炭灰層層往下 → 底部一點金 | 一縷墨往深處沉，穿過一層層霧，在最底部碰到一顆發光的金色種子 |
| E-M11 | 金錢靈氣療癒師與導師授證課程 | 4:3 | 液態金、古銅、深棕 | 一股濃稠的液態金穩定地繞成一個循環，持續流動 |
| E-M12 | 愛情靈氣證照課程（鬱金香熱情靈氣導師班） | 4:3 | 珊瑚紅、玫瑰木、蜜桃（不要粉嫩） | 兩股溫暖的流互相纏繞，綻開成一朵像鬱金香的光 |
| E-M13 | 人魚靈氣證照課程 | 4:3 | 深海青綠、湖水藍、暖橘光、珍珠光澤 | 像魚鰭一樣起伏的流體薄紗，在深水中擺動，中心有一團暖橘色的光 |
| E-M14 | 能量身心靈主題工作坊 | 4:3 | 大地色：赭黃、鼠尾草、陶土、石板灰 | 幾團不同顏色的小雲各自飄來，在中央排成一個平衡的圓 |
| E-M15 | 即將推出（直覺力培訓） | 4:3 | 夜藍、靛 + 一點銀光 | 深暗中只露出一部分的淡淡光暈，像剛要浮現 |
| E-F01 | 服務第 2 章開場（原理） | 21:9 | 銀藍 → 水面下的金 | 一條平靜的水平分界線，線下是一層層發光的氣場 |
| E-F02 | 服務第 4 章開場（步驟） | 21:9 | 暖金 → 象牙白 | 一道光流由左往右穿過畫面，途中有四次柔和的脈動 |
| E-F11 | 課程第 3 章開場（θ 波） | 21:9 | 暮色靛藍、青、柔白 | 橫跨整個畫面的平緩正弦波光帶 |
| E-I01 | 困擾（配：重點句與適合對象） | 4:5 | 混濁灰、暗褐 | 一團混濁的墨在原地打轉、纏成結，走不出去 |
| E-I02 | 轉變（配：三大核心轉變） | 4:5 | 灰 → 三道暖光 | 同一團結鬆開，分成三道往上的亮流 |
| E-I03 | 交付保障（配：交付保障） | 4:5 | 銀、淡金 | 一團柔和的氣場被一圈細細的光環穩穩包住 |
| E-I04 | 行前準備（配：行前準備） | 4:5 | 黎明的淡米、淡藍 | 非常安靜，細小的粒子在靜水中慢慢沉澱，畫面大多留白 |
| E-I11 | 從業者（配：身心靈從業者升級通道） | 4:5 | 古銅、金 | 一道主流向外分出許多支流，向四周延伸 |
| E-I18 | 先行體驗（配：先行體驗通道） | 4:5 | 夜色 + 暖金 | 暗處裡一點暖光剛擴散開來，像第一次點亮 |

保留不重生：E-F12（小班教室）、E-I14（教材與證書，日後換實物照）。不用 GPT：E-I12（老師真實照片）。

## 一、商品主圖（E-M01～M15）

### E-M01 心靈引渡人｜一對一深層能量療癒

- 比例／尺寸：4:3，1600×1200
- 依據：「胸口悶脹」「深海重塑」「微光啟航」
- 顏色：深海藍 → 暖金
- 形態：底部一團濃密深藍的結慢慢鬆開，化成一道被引導的流，往上轉亮

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a dense knot of deep sea-blue ink at the bottom slowly loosening and unwinding into one single guided stream that rises, curves gently and turns luminous warm gold at the top. Colour palette: deep sea blue, midnight blue, warm gold, ivory light. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M02 靈性解讀與能量療癒｜一對一專屬諮詢

- 比例／尺寸：4:3，1600×1200
- 依據：「頻率校準」「重新點亮前行的光芒」「五大能量感知系統」
- 顏色：清透天藍、銀 → 金色中心
- 形態：五層柔和的同心光暈正在對齊，中心一點清楚的金光

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: five soft concentric halos of tinted water gently settling into alignment around one clear bright golden centre, like a frequency being tuned into focus. Colour palette: clear sky blue, pale silver, soft white, a bright golden centre. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M03 靈性按摩｜全域氣場修護與脈輪清理

- 比例／尺寸：4:3，1600×1200
- 依據：「排濁」「情緒濁氣」「注入高頻滋養光」
- 顏色：煙灰褐 → 珍珠白、淡金
- 形態：一道直立的光柱，周圍混濁的灰褐色霧被往外洗開，柱內變得清透

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a vertical column of clear light in the centre while murky smoky-taupe clouds of ink are being washed outward and away from it, leaving the column clean, pearly and softly glowing. Colour palette: smoky taupe, muddy grey-brown being cleared into pearl white and pale gold. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M04 人生推進器｜梯次型團體遠距能量調頻

- 比例／尺寸：4:3，1600×1200
- 依據：「金銀紫火焰」「七維高頻光塔」「擴大療癒」
- 顏色：紫、銀、金
- 形態：火焰般往上盤旋的流體，一層層疊成塔狀

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a flame-like column of fluid pigment spiralling upward in seven soft stacked layers, like a tower of rising flame made of ink and light, strong upward momentum. Colour palette: deep violet, silver, gold flame tones; the violet stays elegant and smoky, never neon. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M05 遠距煙供祈福儀式

- 比例／尺寸：4:3，1600×1200
- 依據：「裊裊香煙所到之處，祝福也能到達」「天然陽性降真香材」
- 顏色：琥珀、檀木褐 → 奶油白
- 形態：真實的香煙一縷縷往上捲，半透明、多層

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: real wisps of fragrant smoke curling and rising in several translucent layers, slow and graceful, dissolving into light at the top. Colour palette: warm amber, sandalwood brown, honey, fading into cream white. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M06 五行香水供奉（佛前加持版）

- 比例／尺寸：4:3，1600×1200
- 依據：「五行香氛配比」「把願望寫進純淨香氣裡」
- 顏色：五行：鼠尾草綠（木）、朱紅（火）、赭黃（土）、銀白（金）、墨藍（水），都壓低彩度
- 形態：五滴不同顏色的墨落入水中，各自擴散，在中央交融成一團像香氣的柔霧

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: five drops of differently coloured ink falling into water from five directions, each blooming outward, then meeting and blending in the centre into one soft perfumed haze. Colour palette: muted five elements: sage green, vermilion, ochre, silver white, ink blue-black; all desaturated and harmonious. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M07 豐盛靈氣｜全方位能量調頻與願望顯化

- 比例／尺寸：4:3，1600×1200
- 依據：「8 大高頻靈氣」「豐盛的超級磁鐵」「順流豐盛動能」
- 顏色：蜂蜜金、琥珀、暖白
- 形態：八道柔和的流從四周匯向中心，聚成一朵發光的金色花

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: eight soft streams of glowing pigment flowing in from all around and converging into a radiant blooming centre, like a magnet gathering abundance. Colour palette: honey gold, amber, saffron, warm white glow. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M08 希塔療癒 基礎 DNA 課程

- 比例／尺寸：4:3，1600×1200
- 依據：「θ 波（Theta 4–7 Hz）」「重新看見內在的光」
- 顏色：暮色靛藍、青 → 柔白光
- 形態：幾條平緩、慢速的正弦波光帶層層疊起，中心透出白光

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: several smooth, slow sine-wave ribbons of light and ink layered on top of each other, calm and rhythmic, with a soft white light glowing from within. Colour palette: twilight indigo, deep teal, soft white glow. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M09 希塔療癒 進階 DNA 課程

- 比例／尺寸：4:3，1600×1200
- 依據：「第七界造物源頭」「上千條感覺下載」「透石膏水晶」
- 顏色：白、冰銀、淡藍
- 形態：無數細緻的發光絲線從上方灑落，匯入一團清透如水晶的形體

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a shower of countless fine luminous filaments descending from the top of the frame and pouring into one clear, crystal-like translucent form, like downloads of light. Colour palette: white, icy silver, pale blue, selenite translucency. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M10 希塔療癒 深度信念挖掘班

- 比例／尺寸：4:3，1600×1200
- 依據：「挖出深埋的根」「冰山底層的盲點」「煙霧彈」
- 顏色：深褐、炭灰層層往下 → 底部一點金
- 形態：一縷墨往深處沉，穿過一層層霧，在最底部碰到一顆發光的金色種子

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a plume of ink sinking downward through several layered strata of haze, reaching a single small glowing golden seed at the very bottom; strong sense of depth. Colour palette: deep umber, charcoal, smoky brown layers, one luminous gold point at the bottom. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M11 金錢靈氣療癒師與導師授證課程

- 比例／尺寸：4:3，1600×1200
- 依據：「從清理匱乏到建立穩定現金流」「高頻豐盛練習」
- 顏色：液態金、古銅、深棕
- 形態：一股濃稠的液態金穩定地繞成一個循環，持續流動

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a steady current of molten liquid gold circulating in a smooth continuous loop, rich and dense, like a stable flow that keeps returning. Colour palette: liquid gold, bronze, copper, deep brown shadows. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M12 愛情靈氣證照課程（鬱金香熱情靈氣導師班）

- 比例／尺寸：4:3，1600×1200
- 依據：「鬱金香熱情靈氣」「修復心輪」「溫暖柔和的幸福發光體」
- 顏色：珊瑚紅、玫瑰木、蜜桃（不要粉嫩）
- 形態：兩股溫暖的流互相纏繞，綻開成一朵像鬱金香的光

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: two warm currents of ink intertwining and opening together into a soft tulip-shaped bloom of light, tender and glowing. Colour palette: coral red, rosewood, warm peach, gold; rich and warm, never pastel pink. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M13 人魚靈氣證照課程

- 比例／尺寸：4:3，1600×1200
- 依據：「喚醒深海極致魅力」「臍輪（第二脈輪）療癒」「海洋的浪漫、靈動」
- 顏色：深海青綠、湖水藍、暖橘光、珍珠光澤
- 形態：像魚鰭一樣起伏的流體薄紗，在深水中擺動，中心有一團暖橘色的光

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: undulating veils of fluid pigment waving like fins in deep water, with a pearlescent iridescent sheen and a warm orange glow at the centre. Colour palette: deep teal, aqua, pearlescent white, a warm orange core. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M14 能量身心靈主題工作坊

- 比例／尺寸：4:3，1600×1200
- 依據：「生活工具箱」「能量風水」「生命順流通道」
- 顏色：大地色：赭黃、鼠尾草、陶土、石板灰
- 形態：幾團不同顏色的小雲各自飄來，在中央排成一個平衡的圓

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: several small clouds of different earthy colours drifting in and arranging themselves into one balanced, harmonious circle, playful yet orderly. Colour palette: ochre, sage, terracotta clay, slate grey, a touch of gold. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

### E-M15 即將推出（直覺力培訓）

- 比例／尺寸：4:3，1600×1200（暗版）
- 依據：「即將推出」（暗版，和其他 14 張區隔）
- 顏色：夜藍、靛 + 一點銀光
- 形態：深暗中只露出一部分的淡淡光暈，像剛要浮現

```text
Background: a seamless deep night backdrop (#14110D), almost black, with a faint warm vignette. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a faint halo just beginning to emerge out of deep darkness, only partly revealed, mysterious and quiet. Colour palette: night blue, indigo, a small silver glow. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:3.
```

## 二、寬幅開場圖（E-F01、F02、F11）

### E-F01 服務第 2 章開場（原理）

- 比例／尺寸：21:9，2520×1080
- 依據：原理章的冰山與水面下
- 顏色：銀藍 → 水面下的金
- 形態：一條平靜的水平分界線，線下是一層層發光的氣場

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a calm horizontal boundary across the frame like a still water surface; beneath it, layered glowing aura clouds spread wide and deep. Panoramic, very wide, generous empty space above. Colour palette: silver blue, soft grey above; layered gold and warm light below. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 21:9.
```

### E-F02 服務第 4 章開場（步驟）

- 比例／尺寸：21:9，2520×1080
- 依據：四個步驟由左到右推進
- 顏色：暖金 → 象牙白
- 形態：一道光流由左往右穿過畫面，途中有四次柔和的脈動

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: one stream of luminous pigment travelling from left to right across the frame, gently pulsing four times along the way, each pulse a little brighter. Panoramic, very wide. Colour palette: warm gold, champagne, ivory. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 21:9.
```

### E-F11 課程第 3 章開場（θ 波）

- 比例／尺寸：21:9，2520×1080
- 依據：θ 波 4–7 Hz
- 顏色：暮色靛藍、青、柔白
- 形態：橫跨整個畫面的平緩正弦波光帶

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: long smooth sine-wave ribbons of light and ink stretching across the entire width of the frame, slow and hypnotic. Panoramic, very wide. Colour palette: twilight indigo, deep teal, soft white glow. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 21:9.
```

## 三、直式配圖（E-I01～I04、I11、I18）

### E-I01 困擾（配：重點句與適合對象）

- 比例／尺寸：4:5，1200×1500
- 依據：重點句與適合對象講的是卡住、原地打轉
- 顏色：混濁灰、暗褐
- 形態：一團混濁的墨在原地打轉、纏成結，走不出去

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a murky tangle of grey ink circling in place, knotted and stagnant, unable to flow outward. Colour palette: murky grey, dull brown, muted slate. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:5.
```

### E-I02 轉變（配：三大核心轉變）

- 比例／尺寸：4:5，1200×1500
- 依據：三大核心轉變
- 顏色：灰 → 三道暖光
- 形態：同一團結鬆開，分成三道往上的亮流

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: the same tangled knot of ink unfurling and opening into three bright streams flowing upward and outward, a clear sense of release. Colour palette: grey at the bottom transforming into warm gold, ivory and soft sky blue streams. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:5.
```

### E-I03 交付保障（配：交付保障）

- 比例／尺寸：4:5，1200×1500
- 依據：交付保障
- 顏色：銀、淡金
- 形態：一團柔和的氣場被一圈細細的光環穩穩包住

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a soft aura cloud held calmly inside one thin, clean circular ring of light, contained, safe and protected. Colour palette: silver, pale gold, soft white. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:5.
```

### E-I04 行前準備（配：行前準備）

- 比例／尺寸：4:5，1200×1500
- 依據：行前準備：安靜、不被打擾的空間
- 顏色：黎明的淡米、淡藍
- 形態：非常安靜，細小的粒子在靜水中慢慢沉澱，畫面大多留白

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: very still water where fine particles of pigment slowly settle downward, almost motionless, mostly empty space, deep calm. Colour palette: dawn beige, pale blue, soft ivory. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:5.
```

### E-I11 從業者（配：身心靈從業者升級通道）

- 比例／尺寸：4:5，1200×1500
- 依據：身心靈從業者升級通道
- 顏色：古銅、金
- 形態：一道主流向外分出許多支流，向四周延伸

```text
Background: a seamless warm ivory backdrop (#F7F5F0), evenly back-lit, fading to pure white at the edges. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: one main stream of glowing pigment branching out into many smaller streams that reach outward in every direction, like a practice growing. Colour palette: copper, bronze, gold, warm white. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:5.
```

### E-I18 先行體驗（配：先行體驗通道）

- 比例／尺寸：4:5，1200×1500（暗版）
- 依據：先行體驗通道（暗版）
- 顏色：夜色 + 暖金
- 形態：暗處裡一點暖光剛擴散開來，像第一次點亮

```text
Background: a seamless deep night backdrop (#14110D), almost black, with a faint warm vignette. Medium: real pigment and ink diffusing in clear water, merged with a soft luminous aura-photography gradient, shot with a macro lens; fine analog film grain; soft edges with no hard outlines. Subject: a small warm glow in the darkness just beginning to expand outward, like a first spark of light inviting you closer. Colour palette: deep night, warm gold, amber. Series signature: one thin, delicate thread of champagne gold light runs through the energy body. The energy body fills about two thirds of the frame and stays recognisable as a 300px thumbnail. Constraints: abstract only. NO objects, NO people, NO faces, NO hands, NO text, NO letters, NO numbers, NO symbols, NO logos, NO chakra diagrams, NO sacred geometry, NO stars or planets, NO sparkles, NO lens flare, NO neon, NO pastel candy pink, NO 3D render, NO CGI gloss, NO illustration. Use: hero image for a premium wellness and education brand website, calm, high-end, editorial. Aspect ratio 4:5.
```

## 生完之後怎麼檢查

1. **縮圖並排**：15 張主圖排成 5×3、每張縮到 300px 寬。每張都要能分辨，而且看得出是同一個系列（同背景、同顆粒、都有那條金線）。
2. **放進設計稿看**：打開 `e-services.html`、`e-training.html` 和兩個詳細頁，確認圖放在白底頁面上不突兀、購買框的文字仍然是視線焦點。
3. **沒有字、沒有人、沒有物件**：放大檢查邊角。
4. **不要粉粉的**：E-M12 若偏粉嫩，加一句 "deeper coral and rosewood, less pink" 重生。
