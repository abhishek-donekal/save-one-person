import type { Metadata } from 'next'
import Link from 'next/link'
import ShortsGrid from './ShortsGrid'
import { HEALTH_HACKS, YOUTUBE_CHANNEL } from '@/lib/healthHacks'
import { HEALTH_TOPICS } from '@/lib/healthTopics'
import DonateCallout from '@/components/ui/DonateCallout'

export const metadata: Metadata = {
  title: 'Health Hacks: Free Healthy-Living Tips, Recipes and Videos',
  description: 'Free Health Hacks from Save One Person founder Lauren Finkelstein: short videos and simple tips on stress, water, healthy snacks, smoothies, desserts and living longer. Personal tips, not medical advice.',
  alternates: { canonical: '/health-hacks' },
}

export default function HealthHacksPage() {
  return (
    <>
      <div className="page-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Health Hacks</div>
          <h1 className="display-lg">Small habits. Big <em style={{ color: '#a8740f' }}>miracles.</em></h1>
          <p style={{ marginTop: 24, fontSize: 18, color: 'rgba(255,255,255,0.8)', lineHeight: 1.7 }}>
            Quick videos from Lauren on healthy habits, food, mind, body and faith. Tap any video to watch.
          </p>
        </div>
      </div>
      <div className="page-content">
        <div className="container">
          <nav aria-label="Health topics" style={{ marginBottom: 36 }}>
            <h2 className="display" style={{ fontSize: 'clamp(22px, 3.5vw, 28px)' }}>Tips by topic</h2>
            <div style={{ marginTop: 14, display: 'flex', flexWrap: 'wrap', gap: 10 }}>
              {HEALTH_TOPICS.map((t) => (
                <Link key={t.slug} href={`/health/${t.slug}`} className="btn btn-outline-dark" style={{ padding: '10px 16px', fontSize: 14 }}>
                  {t.label}
                </Link>
              ))}
            </div>
            <p style={{ marginTop: 16, fontSize: 16 }}>
              New: <Link href="/blog/free-health-hacks-for-the-new-year" style={{ fontWeight: 600 }}>7 free health hacks for the new year (and one that can save a life) →</Link>
            </p>
          </nav>
          <ShortsGrid shorts={HEALTH_HACKS} />
          <div style={{ marginTop: 48, textAlign: 'center' }}>
            <a href={YOUTUBE_CHANNEL} target="_blank" rel="noopener noreferrer" className="btn btn-emerald" style={{ padding: '16px 30px', fontSize: 14 }}>
              See More on YouTube →
            </a>
          </div>
          <p style={{ marginTop: 28, fontSize: 13, color: 'var(--muted)', textAlign: 'center', maxWidth: 640, marginLeft: 'auto', marginRight: 'auto' }}>
            These videos share personal experience and are not medical advice. Please talk with your doctor before making changes to your health.
          </p>
        </div>
      </div>
      <DonateCallout />
    </>
  )
}
