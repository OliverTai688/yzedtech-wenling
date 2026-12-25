import { Head, Html, Main, NextScript } from 'next/document';

// 500 錯誤頁的 <html> 與 <body>，和 app/layout.tsx 一樣
export default function Document() {
  return (
    <Html lang="zh-Hant-TW">
      <Head />
      <body className="antialiased min-h-screen bg-background text-foreground">
        <Main />
        <NextScript />
      </body>
    </Html>
  );
}
