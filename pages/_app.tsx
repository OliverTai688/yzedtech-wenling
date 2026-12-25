import '../app/globals.css';
import type { AppProps } from 'next/app';
import ClientLayoutWrapper from '../app/ClientLayoutWrapper';
import { notoSansTC, notoSerifTC } from '../lib/fonts';
import Footer from '../src/components/Footer';
import Header from '../src/components/Header';
import SiteChrome from '../src/components/SiteChrome';
import MotionProvider from '../src/components/motion/MotionProvider';

// 只給 500 錯誤頁（pages/500.tsx）用的外框：字體、頁首、頁尾、浮動按鈕和 app/layout.tsx 一樣。網站的頁面都在 app/。
export default function App({ Component, pageProps }: AppProps) {
  return (
    <MotionProvider>
      <style jsx global>{`
        html {
          --font-noto-sans: ${notoSansTC.style.fontFamily};
          --font-noto-serif: ${notoSerifTC.style.fontFamily};
        }
      `}</style>
      <SiteChrome header={<Header />} footer={<Footer />} widgets={<ClientLayoutWrapper />}>
        <Component {...pageProps} />
      </SiteChrome>
    </MotionProvider>
  );
}
