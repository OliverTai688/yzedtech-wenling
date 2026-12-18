// 新手入門指南（/start）：三修確認稿 v5 附件 N01 全文，逐字轉錄，只移除表情符號。
// 確認稿的「(連結至：…)」與「[ … ]」是連結的指示，不顯示；改成該項目本身的連結（「使用對應既有連結」）。
export interface StartLink {
  label: string;
  href: string;
}

export interface StartPick {
  /** 【】內的名稱，連到對應的既有頁面 */
  name: string;
  /** 沒有對應頁面的項目（YouTube）不給，改列它自己的播放清單連結 */
  href?: string;
  text: string;
  links?: StartLink[];
}

export interface StartScenario {
  id: string;
  title: string;
  situation: { label: string; text: string };
  picksLabel: string;
  picks: StartPick[];
}

export const startContent = {
  title: '新手入門指南',
  lead: '不知道從哪裡開始？這是一份專為你準備的身心靈小白蛻變地圖！',
  welcome: {
    title: '歡迎來到豐盛之翼學苑，你的專屬靈魂充電站！',
    intro: '如果你是第一次接觸身心靈、能量療癒，心裡可能會有這些疑問：',
    questions: ['「這會不會很玄、很迷信？」', '「我完全沒有基礎，學得會嗎？」', '「我只是想解決最近的感情/金錢煩惱，該選哪一個？」'],
    answer:
      '請放心，在這裡，療癒不是虛無縹緲的宗教儀式。 幸運教主 Keila 會用最理性的邏輯、最白話的語言，幫你的大腦「重新開機、清除雜訊」。你不必有任何靈異體質或靈通能力，只要你準備好改變，我們為你準備了最輕鬆、最安全的入門起點。',
  },
  scenariosTitle: '身心靈零基礎小白專屬！3 大情境快速導航',
  scenariosLead: '不知道該怎麼選？請依據你目前「最想改變的事情」，點擊你的專屬起點：',
  scenarios: [
    {
      id: 'start-a',
      title: '選擇 A：我最近好卡，想找人幫我快速解決困擾！',
      situation: { label: '你的現況：', text: '覺得運氣不順、感情卡關、工作壓力大到喘不過氣，希望能有專業的推力幫你一把，但又抽不出太多時間。' },
      picksLabel: '新手推薦解方：',
      picks: [
        {
          name: '【人生推進器 (團體遠距療癒)】',
          href: '/services/group-healing',
          text: '不用出門、不用連線！由老師遠距為你傳送高頻能量，幫你強效清理生活中的無形阻礙、打破僵局，為生命騰出空間迎接新契機。',
        },
        {
          name: '【靈性解讀 (一對一)】',
          href: '/services/spiritual-reading',
          text: '最直接的對話！讓老師為你解析目前的生命狀態，精準點出感情、事業等各面向所需的指引，給你落地的行動建議。',
        },
        {
          name: '【免費 YouTube 公益療癒工作坊】',
          text: '如果想先自己探索，我們為你準備了滿滿的免費影音資源！跟著影片一起練習，無壓力找回好狀態。另有更多非公開的播放清單課程，歡迎直接私訊Line官方帳號你想改變的現況，小編將視需求提供適合你的建議喔。',
          links: [
            { label: '好運體質養成班 (播放清單)', href: 'https://youtube.com/playlist?list=PLUFURmDtCqywOnZH_Q8_vRXiyPwrINaN1&si=EbruyqnzFMlK2uN2' },
            { label: '公益療癒工作坊 (播放清單)', href: 'https://youtube.com/playlist?list=PLUFURmDtCqyy708KiYsc7tZONVtPDLG3Y&si=EffLHG2bfgdVRfin' },
          ],
        },
      ],
    },
    {
      id: 'start-b',
      title: '選擇 B：我想學一套簡單的工具，幫自己招好運、找回平靜！',
      situation: { label: '你的現況：', text: '對身心靈好奇，想學一種簡單、不用花太多時間，就能自己每天保養能量、吸引好事的實用工具。' },
      picksLabel: '新手推薦解方：',
      picks: [
        {
          name: '【《練愛大確幸》實作手帳】',
          href: 'https://booking.wenling.tw/products/love365',
          text: '每天只要 10 分鐘！透過 52 週的肯定句與冥想音檔，循序漸進清理舊包袱，養成閃閃發光的幸運體質。（只要 NT$850，就能把一整年的幸福與讀書會陪伴帶回家，有專屬社群，不定期舉辦專屬補充課程！）',
        },
        {
          name: '【金錢靈氣課程】',
          href: '/training/money-reiki-cert',
          text: '最適合新手的能量入門課！完全不需要靈性背景，照著做就能幫自己清理深層的金錢阻礙，打開財富流動的速度。',
        },
      ],
    },
    {
      id: 'start-c',
      title: '選擇 C：我想學一門能「立即變現」的第二專長！',
      situation: { label: '你的現況：', text: '想發展身心靈副業；或是你已經是塔羅/占卜/命理師，想提升服務價值，希望能學到一門「最快開始收費」的技術。' },
      picksLabel: '新手推薦解方：',
      picks: [
        {
          name: '【金錢靈氣 三階導師班】',
          href: '/training/money-reiki-cert',
          text: '變現最快的身心靈工具！零基礎可學，完訓後立刻就能幫客戶做能量祝福並開始收費接案；完成三階導師班後，甚至還能自己開班教學，打造完美副業！',
        },
        {
          name: '【希塔療癒 基礎 DNA 班】',
          href: '/training/theta-basic',
          text: '打好潛意識轉化的最強基礎！學會這套科學與靈性結合的技術，讓你不只會給建議，還能真正幫人解決問題，擁有一套受用一輩子的開掛工具。',
        },
      ],
    },
  ] satisfies StartScenario[],
  free: {
    title: '免費體驗區',
    heading: '還在猶豫？沒關係，先來免費體驗看看！',
    intro: '我們非常鼓勵你在做決定前，先親身感受能量的美好：',
    items: [
      {
        label: '加入免費 LINE 社群：',
        text: '社群目前有「線上Zoom連續 7-11 天的直播能量療癒體驗會，每次30-60分鐘，價值$1680起，還能抽能量療癒免費體驗」，每月都會有不同的精采主題！加入即可免費上線，親自體驗「人生推進器」、「豐盛靈氣」、「希塔療癒」等高頻能量，看看它們能否為你的人生帶來奇蹟般的轉變！',
        link: { label: '點我加入豐盛之翼學苑 (密碼：168168)', href: 'community' },
      },
      {
        label: '免費聆聽療癒 Podcast：',
        text: '在通勤時間，聽聽 Keila 老師如何用最白話的方式，解開愛情與金錢的盲點。',
        link: { label: '點我前往媒體與出版頁面收聽', href: '/media' },
      },
    ],
  },
  faq: {
    title: '新手常見 FAQ',
    items: [
      {
        q: '我完全沒有靈性基礎，去上課會不會聽不懂？',
        a: '絕對不會！我們的課程專為零基礎設計，Keila 老師最擅長的就是把複雜的能量學，用「最白話、最邏輯」的方式教給你，保證聽得懂、學得會，很多學員是在接觸Keila老師之後，對身心靈開始感興趣進而大量學習的喔！',
      },
      {
        q: '我可以先預約一對一療癒，再決定要不要上課嗎？',
        a: '非常歡迎！很多學員都是先透過「心靈引渡人」一對一療癒，深刻感受到自己生命的轉變後，才決定親自來學習這套工具的喔！',
      },
      {
        q: '我真的不知道自己適合什麼，可以有人幫我評估嗎？',
        a: '沒問題！歡迎隨時私訊我們的 LINE 官方帳號 [@healer.wenling]，簡單告訴我們你目前的困擾，我們會為你推薦最適合的第一步。',
      },
    ],
  },
};
