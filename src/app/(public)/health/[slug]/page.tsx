import type { Metadata } from 'next'
import Link from 'next/link'
import { notFound } from 'next/navigation'
import ShortsGrid from '../../health-hacks/ShortsGrid'
import { HEALTH_HACKS } from '@/lib/healthHacks'
import { HEALTH_TOPICS, getHealthTopic } from '@/lib/healthTopics'
import { PERSON_OF_THE_WEEK as P } from '@/lib/personOfTheWeek'
import SaveOneAlertSignup from '@/components/ui/SaveOneAlertSignup'
import DonateCallout from '@/components/ui/DonateCallout'

interface Props {
  params: Promise<{ slug: string }>
}

export function generateStaticParams() {
  return HEALTH_TOPICS.map((t) => ({ slug: t.slug }))
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  const t = getHealthTopic(slug)
  if (!t) return {}
  return {
    title: { absolute: t.seoTitle },
    description: t.description,
    alternates: { canonical: `https://saveoneperson.org/health/${t.slug}` },
    openGraph: { title: t.seoTitle, description: t.description, url: `https://saveoneperson.org/health/${t.slug}` },
  }
}

export default async function HealthTopicPage({ params }: Props) {
  const { slug } = await params
  const t = getHealthTopic(slug)
  if (!t) notFound()
  const videos = t.videos
    .map((id) => HEALTH_HACKS.find((h) => h.id === id))
    .filter((v): v is (typeof HEALTH_HACKS)[number] => Boolean(v))
  const storyPath = `/urgent-requests/${P.slug}`

  return (
    <>
      <div className="page-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Health Hacks · {t.label}</div>
          <h1 className="display-lg">{t.title}</h1>
          <p style={{ marginTop: 24, fontSize: 18, color: 'rgba(255,255,255,0.85)', lineHeight: 1.7 }}>{t.intro}</p>
        </div>
      </div>

      <div className="page-content">
        <div className="container" style={{ maxWidth: 960 }}>
          <ShortsGrid shorts={videos} />

          <h2 className="display" style={{ marginTop: 48, fontSize: 'clamp(26px, 4vw, 34px)' }}>Simple things you can do</h2>
          <ol style={{ marginTop: 20, paddingLeft: 0, listStyle: 'none', display: 'grid', gap: 14 }}>
            {t.tips.map((tip, i) => (
              <li key={tip.title} style={{ display: 'flex', gap: 16, padding: 20, background: 'var(--secondary)', borderRadius: 'var(--r-2xl)', border: '1px solid var(--border)' }}>
                <span style={{ flex: '0 0 40px', height: 40, borderRadius: 999, background: 'var(--grad-navy)', color: 'white', display: 'grid', placeItems: 'center', fontWeight: 700 }}>{i + 1}</span>
                <div>
                  <div style={{ fontWeight: 700, fontSize: 18 }}>{tip.title}</div>
                  <p style={{ marginTop: 4, fontSize: 16, color: 'var(--muted)', lineHeight: 1.6 }}>{tip.text}</p>
                </div>
              </li>
            ))}
          </ol>

          {P.enabled && (
            <section aria-labelledby="sop-alert" style={{ marginTop: 48, padding: 'clamp(24px, 5vw, 40px)', background: 'var(--grad-navy)', color: 'white', borderRadius: 'var(--r-3xl)', display: 'flex', gap: 28, flexWrap: 'wrap', alignItems: 'center' }}>
              {P.image && (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={P.image} alt={P.name} style={{ width: 180, height: 180, objectFit: 'cover', borderRadius: 'var(--r-2xl)', flex: '0 0 auto' }} />
              )}
              <div style={{ flex: '1 1 300px' }}>
                <div style={{ fontSize: 12, fontWeight: 700, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--emerald-soft)' }}>Save One Person Alert</div>
                <h2 id="sop-alert" className="display" style={{ marginTop: 8, fontSize: 'clamp(24px, 4vw, 32px)', color: 'white' }}>{P.headline}</h2>
                <p style={{ marginTop: 10, fontSize: 16, lineHeight: 1.7, color: 'rgba(255,255,255,0.85)' }}>{t.helpLine}</p>
                <div style={{ marginTop: 18, display: 'flex', gap: 12, flexWrap: 'wrap' }}>
                  <Link href={storyPath} className="btn btn-emerald">Read {P.name.split(' ')[0]}&rsquo;s story →</Link>
                  <Link href="/urgent-requests" className="btn btn-outline-light" style={{ color: 'white', border: '1.5px solid rgba(255,255,255,0.6)' }}>See everyone who needs a living kidney donor</Link>
                </div>
              </div>
            </section>
          )}

          <div style={{ marginTop: 40 }}>
            <SaveOneAlertSignup />
          </div>

          <p style={{ marginTop: 28, fontSize: 13, color: 'var(--muted)', textAlign: 'center', maxWidth: 640, marginLeft: 'auto', marginRight: 'auto' }}>
            These tips and videos share general information and personal experience. They are not medical advice. Please talk with your doctor before making changes to your health.
          </p>
          <nav aria-label="More health topics" style={{ marginTop: 32, textAlign: 'center' }}>
            <div style={{ fontWeight: 700, fontSize: 16 }}>More Health Hacks</div>
            <div style={{ marginTop: 12, display: 'flex', flexWrap: 'wrap', gap: 10, justifyContent: 'center' }}>
              {HEALTH_TOPICS.filter((o) => o.slug !== t.slug).map((o) => (
                <Link key={o.slug} href={`/health/${o.slug}`} className="btn btn-outline-dark" style={{ padding: '8px 14px', fontSize: 13 }}>
                  {o.label}
                </Link>
              ))}
            </div>
            <p style={{ marginTop: 16, fontSize: 15 }}>
              <Link href="/blog/free-health-hacks-for-the-new-year" style={{ fontWeight: 600 }}>7 free health hacks for the new year →</Link>
              {' · '}
              <Link href="/health-hacks" style={{ fontWeight: 600 }}>All Health Hacks videos →</Link>
            </p>
          </nav>
        </div>
      </div>
      <DonateCallout />
    </>
  )
}
