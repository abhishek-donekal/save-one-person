import type { Metadata } from 'next'
import Link from 'next/link'
import { ORG_EIN } from '@/lib/org'
import { stripeDonateUrl } from '@/lib/donate'

export const metadata: Metadata = {
  title: 'Be the Miracle Before December 31: Year-End Giving',
  description: 'Give a tax-deductible year-end gift to Save One Person by December 31. Your gift helps share the stories that find people a living kidney donor.',
  alternates: { canonical: '/year-end' },
}

const STORIES = [
  {
    label: 'Heard on 1010 WINS',
    title: 'One radio story. Hundreds of calls.',
    body: 'When 1010 WINS aired Stuart Zimmer’s story, hundreds of people called to ask about donating. Regina Grebb from the Bronx was the one. She gave Stuart her kidney.',
    href: '/success-stories/1010-wins-radio-picks-up-save-one-alert-and-stuart-gets-a-kidney',
    img: '/images/newsletter/year-end/photo-stuart.jpg',
    alt: 'Regina Grebb and Stuart Zimmer, her living kidney donor recipient',
  },
  {
    label: 'One alert, three countries',
    title: 'From Brooklyn to London to Israel',
    body: 'One Save One Alert reached a mother of five in London. She gave her kidney to 10-year-old Hodaya Amran in Israel. Both are doing well.',
    href: '/success-stories/save-one-alert-saves-another-child',
    img: '/images/newsletter/year-end/photo-hodaya.jpg',
    alt: 'Hodaya Amran, 10, who received a kidney from a living donor in London',
  },
  {
    label: 'A miracle in Jerusalem',
    title: 'Shlomo got his miracle',
    body: 'Shlomo Rosenblum, who runs a home for at-risk teens with his wife Reena, lived with liver disease for 25 years. Today he has his new liver.',
    href: '/success-stories/shlomo-got-his-miracle-a-liver',
    img: '/images/newsletter/year-end/photo-shlomo.jpg',
    alt: 'Shlomo Rosenblum and his wife Reena',
  },
]

const TIERS = [
  { amount: 25, impact: 'Shares one story on social media, reaching hundreds of potential living kidney donors.' },
  { amount: 50, impact: 'Funds email outreach to the media for one patient’s story.' },
  { amount: 100, impact: 'Helps put a story on the radio, where thousands of listeners can hear it.' },
  { amount: 250, impact: 'Helps produce a video story that could reach millions.' },
]

export default function YearEndPage() {
  return (
    <>
      <div className="page-hero shop-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Year-end giving · Tax-deductible for 2026</div>
          <h1 className="display-lg">Be the Miracle <em>Before December 31</em></h1>
          <p className="shop-hero-sub">
            Every living kidney donor we’ve helped find started with one story, told to the right person. Your year-end gift helps us tell the next one.
          </p>
          <div className="shop-hero-actions">
            <a href={stripeDonateUrl(100)} className="btn btn-emerald">Give before December 31</a>
          </div>
        </div>
      </div>

      <div className="page-content">
        <div className="container" style={{ maxWidth: 960 }}>
          <section style={{ background: 'var(--secondary)', borderRadius: 20, padding: 28, marginBottom: 48, fontSize: 18, lineHeight: 1.75, color: 'var(--navy)' }}>
            <div style={{ fontWeight: 800, fontSize: 22, marginBottom: 8 }}>A note from Lauren</div>
            <p style={{ margin: 0 }}>
              Save One Person started with a simple belief: no one should die because their story wasn’t told. When the right story reaches the right person on TV, on the radio or in an email, a stranger can become a living kidney donor. This year, please help us reach even more people in 2027.
            </p>
            <p style={{ margin: '12px 0 0', fontStyle: 'italic' }}>With love and gratitude, Lauren Finkelstein</p>
          </section>

          <h2 className="display" style={{ fontSize: 32, marginBottom: 20 }}>Real people. Real miracles.</h2>
          <section style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: 18, marginBottom: 56 }}>
            {STORIES.map((s) => (
              <div key={s.title} style={{ background: 'var(--white)', border: '1.5px solid var(--border)', borderRadius: 20, padding: 24, display: 'flex', flexDirection: 'column' }}>
                <img src={s.img} alt={s.alt} width={600} height={450} style={{ width: '100%', height: 'auto', borderRadius: 14, marginBottom: 14, objectFit: 'cover' }} />
                <div style={{ fontSize: 12, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: 'var(--emerald)' }}>{s.label}</div>
                <h3 style={{ fontSize: 22, fontWeight: 800, color: 'var(--navy)', margin: '8px 0 10px' }}>{s.title}</h3>
                <p style={{ fontSize: 15, lineHeight: 1.7, color: 'var(--muted)', flex: 1 }}>{s.body}</p>
                <Link href={s.href} style={{ marginTop: 14, color: 'var(--emerald)', fontWeight: 700 }}>Read their story →</Link>
              </div>
            ))}
          </section>

          <h2 className="display" style={{ fontSize: 32, marginBottom: 8 }}>What your year-end gift does</h2>
          <p style={{ color: 'var(--muted)', marginBottom: 20 }}>Tap an amount to give. You can also choose any amount on the next page.</p>
          <section style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(210px, 1fr))', gap: 16, marginBottom: 56 }}>
            {TIERS.map((t) => (
              <a key={t.amount} href={stripeDonateUrl(t.amount)} style={{ display: 'block', background: 'var(--white)', border: '2px solid var(--border)', borderRadius: 20, padding: 22, textDecoration: 'none' }}>
                <div style={{ fontFamily: "'Fraunces', serif", fontSize: 34, fontWeight: 600, color: 'var(--emerald)' }}>${t.amount}</div>
                <p style={{ fontSize: 15, lineHeight: 1.6, color: 'var(--navy)', margin: '6px 0 12px' }}>{t.impact}</p>
                <span style={{ fontWeight: 700, color: 'var(--emerald)' }}>Give ${t.amount} →</span>
              </a>
            ))}
          </section>

          <section style={{ padding: 28, borderRadius: 20, background: '#fffbea', border: '1.5px solid #f2e3a6', marginBottom: 48, display: 'flex', gap: 24, alignItems: 'center', flexWrap: 'wrap' }}>
            <img src="/images/urgent/walker-danek.jpg" alt="Walker Danek, 19 months old, who needs a living kidney donor" width={160} height={160} style={{ borderRadius: 16, objectFit: 'cover', width: 160, height: 160 }} />
            <div style={{ flex: 1, minWidth: 240 }}>
              <div style={{ fontSize: 12, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: '#b45309' }}>Save One Person Alert</div>
              <h2 style={{ fontSize: 24, fontWeight: 800, color: 'var(--navy)', margin: '6px 0 8px' }}>Walker Danek, 19 months old, needs a living kidney donor</h2>
              <p style={{ margin: '0 0 12px', fontSize: 16, lineHeight: 1.7, color: 'var(--muted)' }}>Could you be Walker’s miracle? Any blood type can help. Learn how to get tested, or share his story with three people.</p>
              <Link href="/urgent-requests/walker-danek" className="btn btn-emerald">Help Walker</Link>
            </div>
          </section>

          <section style={{ padding: 28, borderRadius: 20, background: '#eef7f3', border: '1.5px solid #cfe7dc', marginBottom: 48 }}>
            <h2 style={{ fontSize: 22, fontWeight: 800, color: 'var(--navy)', margin: '0 0 8px' }}>Good to know for year-end giving</h2>
            <ul style={{ margin: 0, paddingLeft: 20, fontSize: 16, lineHeight: 1.8, color: 'var(--muted)' }}>
              <li>Save One Person is a 501(c)(3) nonprofit (EIN {ORG_EIN}). Gifts are tax-deductible, and you get a receipt.</li>
              <li>To count for 2026, give by midnight on December 31.</li>
              <li>Giving from a donor-advised fund or giving stock? See <Link href="/donate#daf-stock" style={{ color: 'var(--emerald)', fontWeight: 700 }}>other ways to give</Link>.</li>
              <li>Please check with your tax advisor about your own situation.</li>
            </ul>
          </section>

          <div style={{ textAlign: 'center', marginBottom: 32 }}>
            <a href={stripeDonateUrl(100)} className="btn btn-emerald">Be the Miracle: give today</a>
            <p style={{ marginTop: 12, fontSize: 14, color: 'var(--muted)' }}>
              Creating miracles through the media, one story at a time.
            </p>
          </div>
        </div>
      </div>
    </>
  )
}
