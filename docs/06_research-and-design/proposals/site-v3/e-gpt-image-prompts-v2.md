# 提案 E GPT 生圖提示詞（第二版：讓圖片幫忙賣）

> Superseded by: [`e-gpt-image-prompts-v3.md`](./e-gpt-image-prompts-v3.md)（2026-12-20 改走抽象能量：氣場／漸層／墨水／流體，不放人物）

> 修正 [`e-gpt-image-prompts.md`](./e-gpt-image-prompts.md)（第一版）。第一版生成結果在 `public/images/site-v3/`。
> 對應：RES-007 §9.4。

## 為什麼要改

第一版 26 張質感一致，但幾乎都是「氣氛圖」，不會讓人想買：

| 問題 | 第一版 | 第二版的修正 |
| --- | --- | --- |
| 看不出差別 | 14 張主圖同一張桌子、同一扇窗、同一種斜光 | 每張換場景、換景別（近拍／半身／全景），只統一色調 |
| 看不出買到什麼 | 小船、鑰匙、羅盤等隱喻物，要訪客自己解讀 | 直接拍**文案寫明的交付內容與進行方式**（Zoom 語音、睡覺時遠距施作、14 天報告、官方教材、課堂調製的噴霧……） |
| 沒有人 | 刻意不放人 | 放「像訪客自己」的人：在家、在課堂；只拍側臉、背影、閉眼或手，**不放老師、不正面看鏡頭** |
| 太柔、像 AI | 全部暖米色、金色逆光、霧感 | 真實色彩、清楚主體、有真實陰影，不要金色霧光 |
| 縮圖看不清 | 主體只佔畫面三分之一 | 主體佔約三分之二，在總覽頁縮成小圖也看得出來 |

## 貼給 GPT 的修正指示（先貼這段）

```text
上一批網站圖片質感統一，但看起來像氣氛圖，不會讓人想買。請依下面的提示詞重新生成指定的 18 張，其餘 8 張保留不動。
修正原則：
1. 每張要直接呈現「客人買了之後會經歷什麼、拿到什麼」，不要用隱喻物。
2. 14 張商品主圖彼此要明顯不同：換場景、換景別，只統一色調。
3. 色彩真實、主體清楚、陰影自然，不要金色霧光、不要鏡頭眩光。
4. 主體約佔畫面三分之二，縮小成 400px 寬的縮圖也要看得出是什麼。
5. 可以有人物，但只拍側臉、背影、閉眼或手，不要正面看鏡頭的肖像，也不要出現像老師在授課的人。
6. 畫面裡不能有任何文字、數字、Logo；螢幕與紙張只能是模糊的版面形狀。
輸出規格與上一批相同（同檔名覆蓋、WebP、單張 ≤ 400 KB），並更新 manifest.json。
```

## 總風格（每則都已附上）

```text
Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow.
```

## 這次要重生的 18 張與保留的 8 張

| 處理 | 編號 |
| --- | --- |
| **重生（18）** | E-M01～M15、E-I01、E-I03、E-I11 |
| **保留（8）** | E-F01、F02、F11、F12（章節開場本來就是氣氛圖）；E-I02、I04、I14、I18（已經在交代實際情境） |
| **不用 GPT** | E-I12 老師照片（只用真實照片） |

> **真實照片優先**：E-M06（香氛禮）、E-M09（教材與水晶）、E-M11（開課資產）、E-I14（教材與證書）拍的都是實際存在的東西。客戶手上應該有實物，用手機在窗邊拍一張，說服力會比 GPT 生的高；GPT 版本先當佔位。

---

## 一、商品主圖（4:3，1600×1200）

### E-M01 心靈引渡人｜一對一深層能量療癒

> 依據：線上 Zoom 遠距、閉眼聆聽、無需開鏡頭；會後提供重點筆記。

```text
A Taiwanese woman in her thirties sitting comfortably on a linen sofa at home in the afternoon, eyes closed, wearing wireless earbuds, a blanket over her legs, shoulders relaxed, an open laptop on the side table showing only a soft blurred audio-call screen with no camera image, a glass of water beside it, seen in three-quarter profile, medium shot, the feeling of being safely guided. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M02 靈性解讀與能量療癒｜一對一專屬諮詢

> 依據：Zoom 純語音、不開鏡頭；全程錄音，會後交付重點筆記。

```text
Close-up from the side of a woman sitting at a small cafe-style table by a window at home, talking softly through wireless earbuds with a slight smile, her phone lying face down on the table, next to it a tablet showing a neatly structured summary document as soft blurred lines and headings, a cup of tea, focus on her hands resting near the tablet, medium close-up. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M03 靈性按摩｜全域氣場修護（遠距能量 SPA）

> 依據：遠距施作，當下無需上線、照常生活或睡眠；可為家人進行；14 個工作天後交付文字解析報告。

```text
A calm bedroom in soft early morning light: an adult sleeping peacefully under a white linen duvet, face turned away from the camera, and in the foreground on the bedside table a tablet displaying a neatly formatted multi-page report as soft blurred text blocks, next to a small plant and a glass of water, the tablet in sharp focus and the sleeper softly out of focus, medium shot. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M04 人生推進器｜梯次型團體遠距能量調頻

> 依據：每月梯次、1 個月內 11 次遠距傳送；加入梯次 LINE 社群接收通知；當下無需在電腦前。

```text
A woman walking on a sunny city street in the morning holding a coffee, glancing at her phone with a light smile, the phone screen showing a soft blurred group chat with several message bubbles, seen from the side at waist level, busy but light mood, background softly blurred, conveying that the program runs in the background while she lives her normal day, medium shot. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M05 遠距煙供祈福儀式

> 依據：燃點天然藥草與香材；擇良辰吉日施作；施作後回傳照片。

```text
Documentary close-up of two hands carefully placing dried natural herbs and resin onto glowing charcoal in a traditional brass smoke-offering burner, outdoors on a stone terrace in clear morning light, a thick column of pale smoke rising, small ceramic bowls of herbs neatly arranged beside it, respectful and focused atmosphere, the burner and hands sharp, background of trees softly blurred. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M06 五行香水供奉（佛前加持版）

> 依據：以天然植物複方香氛取代鮮花供奉；回傳祈願卡與香氛的實拍照片；依方案配置香氛好禮（五行香水包、調香、精油靈氣香膏）。**有實物時改拍實物。**

```text
Premium product photograph of an elegant gift set on a dark walnut offering table: five small clear glass perfume vials with brass caps standing in a row inside an open cream gift box, a small tin of balm, and a blank handwritten-style wish card with no visible writing leaning against the box, a softly blurred candle and fresh white flowers in the background, warm side light, crisp reflections on glass, three-quarter angle. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO labels on bottles, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M07 豐盛靈氣｜全方位能量調頻與願望顯化

> 依據：每月固定梯次、全遠距傳送；當下無需在線上，正常生活工作即可。

```text
A Taiwanese woman in her thirties working at a bright, tidy home office desk, sitting upright with a confident relaxed posture, typing on a laptop, a notebook with a few colored tabs and a plant beside her, large window with clear daylight, seen from the side, the mood of steady momentum and things going well, medium shot. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M08 希塔療癒 基礎 DNA 課程

> 依據：安全、無批判的小班學習場域；官方課本＋全彩學員手冊；課堂演練。

```text
A small bright classroom during a practice session: two adult students sitting face to face on chairs, one with eyes closed and hands resting on her knees, the other quietly holding her hand and focusing, other students softly out of focus in the background with open workbooks on their laps, no instructor in frame, warm supportive atmosphere, shot from the side at eye level, medium-wide shot. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M09 希塔療癒 進階 DNA 課程

> 依據：中文版進階官方教材（藍色典藏版）＋全彩學員手冊；加贈天然透石膏水晶；國際證書。**有實物時改拍實物。**

```text
Top-down flat lay on a light grey linen tablecloth: a deep blue hardcover book with a plain cover, a spiral-bound full-color student handbook slightly open showing blurred colorful diagrams, a natural white selenite crystal wand, a blank certificate on thick cream paper with a small gold foil seal, and a pen, neatly arranged with even spacing like a product kit, soft daylight with gentle shadows. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M10 希塔療癒 深度信念挖掘班

> 依據：清晰嚴謹的挖掘技術；學員課後持續互相挖掘。

```text
Two adult women in a focused one-on-one practice at a small round table in a bright room, one asking a question while leaning forward attentively and taking notes, the other looking down thoughtfully mid-answer, shot over the shoulder of the note-taker so her face is not visible and the other is in profile, a workbook and two glasses of water on the table, serious, clear and engaged atmosphere, medium shot. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M11 金錢靈氣療癒師與導師授證課程

> 依據：三階架構到導師開課；教材電子檔、試教練習；願望顯化手帳；豐盛靈氣香水。**有實物時改拍實物。**

```text
Business-like still life on a dark walnut desk, shot at a 45-degree angle: an open laptop showing a blurred presentation slide layout, a hardcover planner with several gold page tabs, a small gold-capped perfume bottle without a label, a blank certificate in a simple frame, and a neat stack of blank business cards, crisp window light from the left, the feeling of a professional ready to run her own practice. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO currency, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M12 愛情靈氣證照課程（鬱金香熱情靈氣導師班）

> 依據：課堂現場調製加持的隨身能量噴霧；《練愛大確幸》幸福手帳。

```text
Close-up of a woman's hands spraying a small clear glass spray bottle into the air in soft morning light, a fine visible mist, a vase of cream and apricot tulips softly blurred behind her, a small hardcover journal on the table in the foreground, her face out of frame except a hint of a smiling chin, fresh and confident mood, medium close-up. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO labels, NO watermark, NO pink, NO red, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M13 人魚靈氣證照課程

> 依據：人魚靈氣寶盒製作；紙本學員教材（符文詳解、施作步驟、寶盒製作全攻略）。

```text
Close-up of two hands assembling a small treasure box on a pale wooden table: a palm-sized glass-lidded wooden box being filled with small seashells, pearls and a tiny folded paper note, an open paper workbook beside it showing blurred step-by-step photos, soft daylight, careful and joyful handmade feeling, three-quarter overhead angle. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO mermaid figures, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M14 能量身心靈主題工作坊

> 依據：實體精緻小班或 Zoom 直播；只提供生活工具箱，下課就知道回家怎麼做；可企業包班。

```text
A lively small-group workshop around a long wooden table: five adults leaning in and trying a hands-on exercise together, notebooks, pens and tea cups on the table, two of them laughing, faces mostly in profile or turned toward each other, no instructor in frame, bright daylight from large windows, candid documentary feel, wide medium shot from the end of the table. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, clear separation between subject and background, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

### E-M15 即將推出（直覺力培訓）

> 「即將推出」用暗一點、留懸念的畫面，和其他 14 張區隔。

```text
A quiet room at blue hour: an empty upholstered chair facing a large window, the sky outside deep blue fading to warm on the horizon, a closed notebook and a pen waiting on a small side table, a single warm lamp just switched on, shot from behind the chair, a sense of anticipation, medium-wide shot. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, crisp focus, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. The main subject fills about two thirds of the frame and stays readable as a small thumbnail. NO people, NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:3.
```

---

## 二、直式配圖重生 3 張（4:5，1200×1500）

### E-I01 困擾（配：重點句與適合對象）

```text
Vertical photograph of a woman sitting on the edge of her bed late at night, elbows on knees, hands holding her phone loosely, looking down, face in shadow and in profile, the room lit only by a small bedside lamp, quiet and heavy mood but not dramatic, real and relatable. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, crisp focus on the main subject, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:5.
```

### E-I03 交付保障（配：交付保障）

> 依據：會後提供整合對話精華與行動處方的文字摘要。

```text
Vertical close-up of a woman's hands holding a tablet at a breakfast table in the morning, the screen showing a clean structured summary document with headings and bullet points as soft blurred shapes, a cup of coffee and a notebook with a pen nearby where she has started writing a short to-do list (blurred), crisp daylight, the feeling of clear next steps. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus on the main subject, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. People are ordinary East Asian adults, shown in profile, from behind, with eyes closed, or partly out of frame; never a frontal portrait looking at the camera. Screens and paper show only soft blurred shapes, never readable text. NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:5.
```

### E-I11 從業者（配：身心靈從業者升級通道）

```text
Vertical photograph of a small, professional private consultation room ready for a client: two comfortable armchairs angled toward each other, a low table with a box of tissues, a glass carafe of water, a closed notebook and a tablet showing a blurred booking calendar, a framed blank certificate on the wall, plant in the corner, clean daylight, seen from the doorway, no people, the feeling of a well-run independent practice. Premium commercial lifestyle photography for a professional wellness and education brand, true-to-life colors, clean neutral white balance with warm accents, crisp focus, gentle contrast with real shadows, no golden haze, no lens flare, magazine quality. Screens and paper show only soft blurred shapes, never readable text. NO people, NO text, NO letters, NO numbers, NO logos, NO watermark, NO pink, NO purple, NO neon, NO religious statues or deity figures, NO tarot imagery, NO illustration, NO 3D render, NO fantasy glow. Aspect ratio 4:5.
```

---

## 生完之後怎麼檢查

1. **縮圖測試**：15 張主圖排成 5×3、每張縮到 300px 寬，每一張都要說得出「這是在賣什麼」，而且彼此不像。
2. **有沒有字**：放大檢查螢幕、紙張、瓶身；出現可讀的字、數字或 Logo 就重生。
3. **人物**：不能有正面看鏡頭的臉；不能有人看起來像老師在台前授課。
4. **對文案**：每張的「依據」都來自該商品頁的原文；畫面不能出現文案沒寫的交付物（例如文案沒說有實體寄送，就不要拍包裹）。
5. **使用規則**：生成的人物只當情境示意，**不能放在學員見證旁邊**，也不能標成真實學員或真實課堂。
