import type { Metadata } from 'next'
import Image from 'next/image'
import Link from 'next/link'
import { notFound } from 'next/navigation'
import { PRESS_CLIPS } from '@/lib/pressClips'
import SharePanel from '@/components/ui/SharePanel'

interface Props {
  params: Promise<{ slug: string }>
}

export function generateStaticParams() {
  return PRESS_CLIPS.map((c) => ({ slug: c.slug }))
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  const c = PRESS_CLIPS.find((x) => x.slug === slug)
  if (!c) return {}
  return {
    title: `${c.title} | ${c.outlet}`,
    description: c.summary[0].length > 155 ? c.summary[0].slice(0, c.summary[0].lastIndexOf(' ', 152)) + '…' : c.summary[0],
    alternates: { canonical: `/media/press/${slug}` },
    openGraph: { images: [c.image] },
  }
}

export default async function PressClipPage({ params }: Props) {
  const { slug } = await params
  const c = PRESS_CLIPS.find((x) => x.slug === slug)
  if (!c) notFound()

  return (
    <>
      <div className="page-hero" style={{ paddingBottom: 48 }}>
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">📰 In Print</div>
          <h1 className="display-lg" style={{ fontSize: 'clamp(30px,5vw,56px)' }}>{c.title}</h1>
          <p style={{ marginTop: 14, fontSize: 'clamp(22px,3.2vw,32px)', fontWeight: 800, color: '#FFD23F', letterSpacing: '.02em' }}>📰 From the {c.outlet}</p>
          {c.date && <p style={{ marginTop: 8, fontSize: 15, color: 'rgba(255,255,255,0.6)' }}>{c.date}</p>}
        </div>
      </div>

      <div className="page-content">
        <div className="container-md">
          <div style={{ display: 'flex', flexDirection: 'column', gap: 18, fontSize: 17, lineHeight: 1.8, color: 'rgba(28,32,41,0.85)', marginBottom: 32 }}>
            {c.summary.map((p, i) => <p key={i}>{p}</p>)}
          </div>
          {c.link && (
            <a href={c.link} target="_blank" rel="noopener noreferrer" className="btn btn-emerald" style={{ marginBottom: 32, padding: '15px 30px', fontSize: 17, display: 'inline-block' }}>
              Read the full article on {c.outlet} →
            </a>
          )}

          <a href={c.image} target="_blank" rel="noopener noreferrer" style={{ display: 'block', borderRadius: 'var(--r-3xl)', overflow: 'hidden', boxShadow: 'var(--shadow-soft)', background: '#fff' }}>
            <Image src={c.image} alt={`${c.outlet}: ${c.title}`} width={c.w} height={c.h} sizes="(max-width: 896px) 100vw, 896px" style={{ width: '100%', height: 'auto' }} priority />
          </a>
          <p style={{ marginTop: 10, fontSize: 13, color: 'var(--muted)' }}>{c.link ? 'Photo: Lauren Finkelstein' : 'Tap the clipping to open it full size.'}</p>

          <div style={{ marginTop: 32 }}>
            <SharePanel path={`/media/press/${c.slug}`} text={`${c.outlet} featured Save One Person: ${c.title}`} label="Share this story" align="left" />
          </div>

          <div style={{ marginTop: 56, padding: 36, background: 'var(--secondary)', borderRadius: 'var(--r-3xl)', textAlign: 'center' }}>
            <h2 className="display" style={{ fontSize: 26, marginBottom: 12 }}>One Story Can Save a Life</h2>
            <p style={{ fontSize: 15, color: 'var(--muted)', maxWidth: 520, margin: '0 auto 24px' }}>
              Media coverage is how patients find their match. Help us reach more people.
            </p>
            <div style={{ display: 'flex', gap: 12, justifyContent: 'center', flexWrap: 'wrap' }}>
              <Link href="/urgent-requests" className="btn btn-emerald" style={{ padding: '13px 26px' }}>See Who Needs Help</Link>
              <Link href="/donate" className="btn btn-navy" style={{ padding: '13px 26px' }}>Donate</Link>
            </div>
          </div>

          <div style={{ marginTop: 40 }}>
            <Link href="/media#articles" style={{ fontSize: 14, fontWeight: 600, color: 'var(--muted)', display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              ← All Media Coverage
            </Link>
          </div>
        </div>
      </div>
    </>
  )
}
