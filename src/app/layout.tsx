import type { Metadata } from 'next'
import { Inter, Fraunces } from 'next/font/google'
import './globals.css'
import Script from 'next/script'
import { DONATION_VARIANTS } from '@/lib/shop/checkout'

const inter = Inter({
  subsets: ['latin'],
  variable: '--font-inter',
  display: 'swap',
})

const fraunces = Fraunces({
  subsets: ['latin'],
  variable: '--font-fraunces',
  display: 'swap',
  axes: ['opsz'],
})

export const metadata: Metadata = {
  metadataBase: new URL('https://saveoneperson.org'),
  title: {
    default: 'Save One Person — One Introduction Can Save a Life',
    template: '%s | Save One Person',
  },
  description:
    'Save One Person uses the power of media, storytelling, and human connection to help people in need of living kidney donors, liver donors, bone marrow matches, and other life-saving miracles find the support they need.',
  keywords: [
    'organ donation',
    'living donor',
    'kidney donation',
    'bone marrow',
    'liver donation',
    'save a life',
    'nonprofit',
  ],
  authors: [{ name: 'Lauren Finkelstein' }],
  creator: 'Save One Person',
  alternates: {
    canonical: '/',
  },
  openGraph: {
    type: 'website',
    locale: 'en_US',
    url: 'https://saveoneperson.org',
    siteName: 'Save One Person',
    title: 'Save One Person — One Introduction Can Save a Life',
    description:
      'Connecting patients who need living organ donors and bone marrow matches with the people who can save their lives.',
    images: [
      {
        url: '/images/og-miracles.jpg',
        width: 1200,
        height: 630,
        alt: 'Miracles happen — Save One Person',
      },
    ],
  },
  twitter: {
    card: 'summary_large_image',
    images: ['/images/og-miracles.jpg'],
    title: 'Save One Person — One Introduction Can Save a Life',
    description:
      'Connecting patients who need living organ donors and bone marrow matches with the people who can save their lives.',
  },
  robots: {
    index: true,
    follow: true,
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={`${inter.variable} ${fraunces.variable}`}>
      <head>
        <link rel="preconnect" href="https://stalwart-puffpuff-744c94.netlify.app" crossOrigin="anonymous" />
        <link rel="dns-prefetch" href="https://images.unsplash.com" />
      </head>
      <body style={{ fontFamily: "'Inter', sans-serif" }}>
        {children}
        {/* Google tag: Google Analytics G-8W5DN2825L and Google Ads AW-599305263 */}
        <Script src="https://www.googletagmanager.com/gtag/js?id=AW-599305263" strategy="afterInteractive" />
        <Script id="google-tag" strategy="afterInteractive">
          {`window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'G-8W5DN2825L');
gtag('config', 'AW-599305263');
document.addEventListener('click', function (e) {
  try {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var h = a.href || '';
    var ids = ${JSON.stringify(DONATION_VARIANTS.map((v) => String(v.shopifyId)))};
    var isDonation = h.indexOf('donate.stripe.com/') !== -1 || h.indexOf('kit.com/products/donate-any-amount') !== -1 ||
      (h.indexOf('save-one-person.myshopify.com/cart/') !== -1 && ids.some(function (id) { return h.indexOf(id + ':') !== -1; }));
    if (isDonation) gtag('event', 'donate_click', { link_url: h, transport_type: 'beacon' });
  } catch (err) {}
}, true);`}
        </Script>
      </body>
    </html>
  )
}
