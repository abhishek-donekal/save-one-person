import type { Metadata } from 'next'
import Link from 'next/link'
import { ORG_EIN } from '@/lib/org'
import { stripeDonateUrl } from '@/lib/donate'

export const metadata: Metadata = {
  title: '12 Days of Miracles: True Living Kidney Donor Stories',
  description: 'Twelve true stories of people who became living kidney donors and saved a life after seeing a story on TV, radio or online. One miracle a day, December 20 to 31.',
  alternates: { canonical: '/12-miracles' },
}

const DAYS = [
  { day: 1, date: 'Sun, Dec 20', title: 'Frank Biscardi found his living donor', href: '/success-stories' },
  { day: 2, date: 'Mon, Dec 21', title: 'Bonnie LaRossa’s kidney swap saved 8 lives', href: '/success-stories/bonnie-larossa-saved-8-lives-kidney-swap' },
  { day: 3, date: 'Tue, Dec 22', title: 'Anthony Daniels saved his own life, then helped 50+ others find matches', href: '/success-stories' },
  { day: 4, date: 'Wed, Dec 23', title: 'Adam Krief’s donor drives matched seven people', href: '/success-stories' },
  { day: 5, date: 'Thu, Dec 24', title: '1010 WINS aired Stuart Zimmer’s story, and Regina Grebb gave her kidney', href: '/success-stories/1010-wins-radio-picks-up-save-one-alert-and-stuart-gets-a-kidney' },
  { day: 6, date: 'Fri, Dec 25', title: 'Sara Toffoli saw a man on TV and gave him her kidney', href: '/success-stories/sara-watches-tv-sees-a-man-who-needs-to-be-saved-and-saves-a-life' },
  { day: 7, date: 'Sat, Dec 26', title: 'Dr. Ronald Richman: the doctor who saved lives, saved by a stranger', href: '/success-stories/donor-match-for-dr-ronald-richman-md' },
  { day: 8, date: 'Sun, Dec 27', title: 'Noah Orchard gets a liver', href: '/success-stories' },
  { day: 9, date: 'Mon, Dec 28', title: 'Marisa gave her kidney to a stranger, Hershey Fellig', href: '/success-stories/marisa-gives-kidney-to-a-stranger' },
  { day: 10, date: 'Tue, Dec 29', title: 'John Schoueten, saved by Tami Brody, now serves in the US Army', href: '/success-stories/john-gets-his-life-saved-by-tami-after-she-reads-save-one-alert' },
  { day: 11, date: 'Wed, Dec 30', title: 'A London mother of five gave her kidney to Hodaya Amran in Israel', href: '/success-stories/save-one-alert-saves-another-child' },
  { day: 12, date: 'Thu, Dec 31', title: 'Torrey Greene: a complete stranger saw his story', href: '/success-stories/torrey-receives-a-living-kidney-donor-from-a-complete-stranger' },
]

const GIFTS = [
  { amount: 18, name: 'Miracle Friend' },
  { amount: 47, name: 'Miracle Maker' },
  { amount: 180, name: 'Miracle Partner' },
  { amount: 500, name: 'Miracle Builder' },
]

export default function TwelveMiraclesPage() {
  return (
    <>
      <div className="page-hero shop-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">December 20 to 31, 2026</div>
          <h1 className="display-lg">12 Days of <em>Miracles</em></h1>
          <p className="shop-hero-sub">
            Twelve true stories of strangers who became living kidney donors and saved a life. One miracle a day, by email and on YouTube, Instagram, TikTok and Facebook.
          </p>
          <div className="shop-hero-actions">
            <a href={stripeDonateUrl(47)} className="btn btn-emerald">Help us tell the next story</a>
          </div>
        </div>
      </div>

      <div className="page-content">
        <div className="container" style={{ maxWidth: 960 }}>
          <h2 className="display" style={{ fontSize: 32, marginBottom: 20 }}>The 12 miracles</h2>
          <section style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: 16, marginBottom: 56 }}>
            {DAYS.map((d) => (
              <Link key={d.day} href={d.href} style={{ display: 'block', background: 'var(--white)', border: '1.5px solid var(--border)', borderRadius: 20, padding: 22, textDecoration: 'none' }}>
                <div style={{ fontSize: 12, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: 'var(--emerald)' }}>Day {d.day} · {d.date}</div>
                <p style={{ fontSize: 17, fontWeight: 700, lineHeight: 1.45, color: 'var(--navy)', margin: '8px 0 0' }}>{d.title}</p>
              </Link>
            ))}
          </section>

          <h2 className="display" style={{ fontSize: 32, marginBottom: 8 }}>Be part of the next miracle</h2>
          <p style={{ color: 'var(--muted)', marginBottom: 20 }}>Every gift helps us tell the story of someone who still needs a living kidney donor. Gifts are tax-deductible for 2026 when given by December 31.</p>
          <section style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: 16, marginBottom: 48 }}>
            {GIFTS.map((g) => (
              <a key={g.amount} href={stripeDonateUrl(g.amount)} style={{ display: 'block', background: 'var(--white)', border: '2px solid var(--border)', borderRadius: 20, padding: 22, textDecoration: 'none' }}>
                <div style={{ fontFamily: "'Fraunces', serif", fontSize: 34, fontWeight: 600, color: 'var(--emerald)' }}>${g.amount}</div>
                <p style={{ fontSize: 15, fontWeight: 700, color: 'var(--navy)', margin: '6px 0 12px' }}>{g.name}</p>
                <span style={{ fontWeight: 700, color: 'var(--emerald)' }}>Give ${g.amount} →</span>
              </a>
            ))}
          </section>

          <section style={{ padding: 28, borderRadius: 20, background: '#fffbea', border: '1.5px solid #f2e3a6', marginBottom: 48 }}>
            <div style={{ fontSize: 12, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: '#b45309' }}>For businesses</div>
            <h2 style={{ fontSize: 24, fontWeight: 800, color: 'var(--navy)', margin: '6px 0 8px' }}>Sponsor a day for $1,000</h2>
            <p style={{ margin: '0 0 12px', fontSize: 16, lineHeight: 1.7, color: 'var(--muted)' }}>
              Your business name and logo go on that day’s video, email and posts: “Today’s miracle is brought to you by [your business].” Days are first come, first served.
            </p>
            <a href="/contact?subject=Sponsor%20a%20day%20of%2012%20Days%20of%20Miracles" className="btn btn-emerald">Hold a day for my business</a>
          </section>

          <section style={{ padding: 28, borderRadius: 20, background: '#eef7f3', border: '1.5px solid #cfe7dc', marginBottom: 48 }}>
            <h2 style={{ fontSize: 22, fontWeight: 800, color: 'var(--navy)', margin: '0 0 8px' }}>Get each miracle in your inbox</h2>
            <p style={{ margin: '0 0 12px', fontSize: 16, lineHeight: 1.7, color: 'var(--muted)' }}>
              Join the Save One Alert email, and subscribe on YouTube to see every story.
            </p>
            <a href="https://www.youtube.com/@SavePerson1?sub_confirmation=1" className="btn btn-emerald">Subscribe on YouTube</a>
          </section>

          <p style={{ textAlign: 'center', fontSize: 14, color: 'var(--muted)', marginBottom: 32 }}>
            Save One Person is a 501(c)(3) nonprofit (EIN {ORG_EIN}). Creating miracles through the media, one story at a time.
          </p>
        </div>
      </div>
    </>
  )
}
