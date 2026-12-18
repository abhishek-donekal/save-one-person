import type { Metadata } from 'next'
import Link from 'next/link'
import { SAVE_ONE_ALERTS } from '@/lib/saveOneAlerts'
import SaveOneAlertVideo from '@/components/ui/SaveOneAlertVideo'
import SaveOneAlertSignup from '@/components/ui/SaveOneAlertSignup'

export const metadata: Metadata = {
  title: 'Save One Alert: Breaking News for People Who Need a Living Donor',
  description: 'Watch every Save One Person Alert: breaking-news videos about real people who need a living kidney donor, and how you can help each one, even if you are not their match.',
  alternates: { canonical: '/save-one-alerts' },
}

export default function SaveOneAlertsPage() {
  const [latest, ...rest] = SAVE_ONE_ALERTS
  return (
    <>
      <div className="page-hero" style={{ paddingBottom: 56 }}>
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">🚨 Breaking News</div>
          <h1 className="display-lg" style={{ fontSize: 'clamp(34px,5.5vw,64px)' }}>Save One Alert</h1>
          <p style={{ marginTop: 16, fontSize: 19, color: 'rgba(255,255,255,0.8)', maxWidth: 680, marginInline: 'auto' }}>
            Every week we put one person who needs a living donor in the news. Watch their alert, then help: get screened, or share it with three people.
          </p>
        </div>
      </div>

      <div className="page-content">
        <div className="container">
          {latest && (
            <section style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: 36, alignItems: 'center', marginBottom: 64 }}>
              <div style={{ maxWidth: 380, width: '100%', justifySelf: 'center' }}>
                <SaveOneAlertVideo a={latest} />
              </div>
              <div>
                <div className="section-label" style={{ color: '#b91c1c' }}>Latest Alert</div>
                <h2 className="display" style={{ marginTop: 8 }}>{latest.headline}</h2>
                <p style={{ marginTop: 16, fontSize: 17, color: 'var(--muted)', lineHeight: 1.7 }}>
                  You don&apos;t have to be a match to help. Through a paired exchange, you can donate on someone&apos;s behalf and they receive a compatible kidney. Can&apos;t donate? Sharing their alert could reach the person who saves their life.
                </p>
                <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap', marginTop: 24 }}>
                  <Link href={`/urgent-requests/${latest.slug}`} className="btn btn-emerald">Read {latest.name}&apos;s Story</Link>
                  <Link href="/urgent-requests" className="btn btn-outline-navy">Everyone Who Needs Help</Link>
                </div>
              </div>
            </section>
          )}

          {rest.length > 0 && (
            <section>
              <div className="section-label">Earlier Alerts</div>
              <h2 className="display" style={{ marginTop: 8, marginBottom: 28 }}>They still need you.</h2>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(240px, 1fr))', gap: 24 }}>
                {rest.map((a) => <SaveOneAlertVideo key={a.slug} a={a} />)}
              </div>
            </section>
          )}

          <section style={{ marginTop: 72 }}>
            <SaveOneAlertSignup />
          </section>
        </div>
      </div>
    </>
  )
}
