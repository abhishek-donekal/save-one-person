import type { Metadata } from 'next'
import Link from 'next/link'
import { createClient } from '@/lib/supabase/server'
import { MediaCardView, type MediaCard } from './MediaCards'
import YouTubeFacade from '@/components/ui/YouTubeFacade'
import { PRESS_CLIPS, CLIP_FOR_MEDIA_SLUG } from '@/lib/pressClips'

function youtubeThumb(url: string | null): string | null {
  if (!url) return null
  const m = url.match(/(?:youtube\.com\/(?:watch\?v=|embed\/|v\/)|youtu\.be\/)([A-Za-z0-9_-]{11})/)
  return m ? `https://img.youtube.com/vi/${m[1]}/hqdefault.jpg` : null
}

export const metadata: Metadata = {
  title: 'In the Media: PIX11, NY1, FOX 5, 1010 WINS & More',
  description: 'Save One Person and founder Lauren Finkelstein in the news: TV, radio and podcast appearances on PIX11, NY1, FOX 5, 1010 WINS, the Tony Robbins Podcast and more.',
  alternates: { canonical: '/media' },
}



type MediaItem = {
  id: string
  title: string
  outlet_name: string
  media_type: string
  url: string | null
  slug: string | null
  thumbnail_url: string | null
  published_date: string | null
  featured: boolean | null
}

export default async function MediaPage() {
  const supabase = await createClient()
  const { data: media } = await supabase
    .from('media_entries')
    .select('*')
    .order('published_date', { ascending: false, nullsFirst: false })

  const fixOutlet = (o: string | null) => {
    const n = (o || 'Save One Person').trim()
    if (/^pix ?11$/i.test(n)) return 'PIX11'
    if (/^ehealth radio$/i.test(n)) return 'eHealth Radio'
    if (/^shoutoutmiami$/i.test(n)) return 'ShoutoutMiami'
    return n
  }
  // A few old thumbnails are tiny logos (e.g. 135x100) that turn into a blurry gray
  // block when stretched across a card. Show the branded text cover for those instead.
  const TINY_LOGO_THUMBS = ['1010-e1746811183584.png', 'OUR-TOWN.png']
  const isTinyLogo = (u: string | null) => !!u && TINY_LOGO_THUMBS.some((f) => u.endsWith(f))
  // Lauren (Nov 23): show the star themselves as the freeze frame, not the title card.
  const THUMB_OVERRIDES: Record<string, string> = {
    'andy-garcia-saves-lives-with-us': 'https://img.youtube.com/vi/R_jTjcJyo4Y/hq1.jpg',
    'michael-rapaport-endorses-saving-lives-through-the-media': 'https://img.youtube.com/vi/o_IuYMbjO2c/hq2.jpg',
    // Lauren (Dec 18): real video frames instead of logo/graphic thumbnails.
    'fox-picks-up-save-one-alert': 'https://img.youtube.com/vi/zWyr-fi42MI/hq1.jpg',
    'pix11-saves-a-life-with-save-one-person-florida-teacher-finds-nj-kidne': '/images/media/torrey-greene.jpg', // Lauren (Dec 19): Torrey Greene himself, not the Rebecca video
    'rebeccas-legacy-pix11-on-drivers-license-bone-marrow-kits': 'https://img.youtube.com/vi/ayufzKXUjAE/hq2.jpg',
    // Lauren (Dec 19): Our Town card had no picture; show Lauren herself.
    'saving-lives-from-the-upper-east-side': 'https://img.youtube.com/vi/aVic2Qqg5QY/hq1.jpg',
    'nycs-top-50-heroes-1010-wins-features-lauren-finkelstein': 'https://img.youtube.com/vi/sg74nXwzreE/hq1.jpg',
  }
  // Lauren (Dec 18): real press clippings from her press file replace stock photos.
  for (const [mslug, cslug] of Object.entries(CLIP_FOR_MEDIA_SLUG)) {
    const c = PRESS_CLIPS.find((x) => x.slug === cslug)
    if (c) THUMB_OVERRIDES[mslug] = c.image
  }
  // Lauren (Dec 19): show Steven Scarduzio's full face on this card.
  for (const k of Object.keys(THUMB_OVERRIDES)) {
    if (/national-enquirer-readers-offer-to-donate-kidney/.test(THUMB_OVERRIDES[k])) THUMB_OVERRIDES[k] = '/images/media/ne-scarduzio-card.jpg'
    // Lauren (Dec 19): full headline on Jewish Week; her full face on Cosmo and Hi.
    if (/from-advertiser-to-lifesaver/.test(THUMB_OVERRIDES[k])) THUMB_OVERRIDES[k] = '/images/media/jewish-week-card.jpg'
    if (/cosmopolitan-fun-fearless-female/.test(THUMB_OVERRIDES[k])) THUMB_OVERRIDES[k] = '/images/media/cosmo-card.jpg'
    if (/hi-magazine-lauren-finkelstein/.test(THUMB_OVERRIDES[k])) THUMB_OVERRIDES[k] = '/images/media/hi-card.jpg'
  }
  // Lauren (Dec 19): drop the empty 'Magazine Articles on Save One Person' card.
  const RADIO_LINKS: Record<string, string> = {
    'ehealth-radio-covers-save-one-persons-journey': 'https://ehealthradio.podbean.com/e/save-1-person-creating-massive-awareness-for-people-in-need-of-living-organ-donors',
    'get-real-stay-true-podcast-with-loren-lahav': 'https://podcasts.apple.com/us/podcast/111-the-heart-behind-save-one-person-with/id1472439669?i=1000644388537',
  }
  const SHOUTOUT_IMG = 'https://cdn.shoutoutmiami.com/wp-content/uploads/2023/03/c-PersonalLaurenFinkelstein__lauren_1677639826960.jpg'
  const items = ((media || []) as MediaItem[]).filter((m) => !/^magazine articles on save one person$/i.test((m.title || '').trim()))
  const cards: MediaCard[] = items.map((m) => ({
    id: m.id,
    title: m.title,
    outlet: fixOutlet(m.outlet_name),
    // Lauren (Dec 19): ShoutoutMiami is a magazine article, not radio.
    type: fixOutlet(m.outlet_name) === 'ShoutoutMiami' ? 'article' : m.media_type,
    // Lauren (Dec 19): eHealth Radio and the Loren Lahav podcast cards open the actual episodes.
    // Lauren (Dec 19): the ShoutoutMiami card goes straight to her real interview (Mar 22, 2023), with her photo from it.
    href: RADIO_LINKS[m.slug || ''] || (fixOutlet(m.outlet_name) === 'ShoutoutMiami' ? '/media/press/shoutoutmiami-meet-lauren-finkelstein' : m.slug ? `/media/${m.slug}` : (m.url || '/media')),
    thumb: fixOutlet(m.outlet_name) === 'ShoutoutMiami' ? SHOUTOUT_IMG : (m.slug && THUMB_OVERRIDES[m.slug]) || (isTinyLogo(m.thumbnail_url) ? null : m.thumbnail_url) || youtubeThumb(m.url),
    featured: !!m.featured,
  }))
  // Lauren (Nov 23): more of her TV pieces from the Save One Person YouTube channel, incl. PIX11 "Help Me Howard".
  const yt = (id: string) => `https://www.youtube.com/watch?v=${id}`
  const EXTRA_TV: MediaCard[] = [
    { id: 'yt-aguW8OjSI7A', title: 'Help Me Howard: PIX11\u2019s Howard Thompson Helps Find a Living Kidney Donor', outlet: 'PIX11', type: 'tv', href: yt('aguW8OjSI7A'), thumb: 'https://img.youtube.com/vi/aguW8OjSI7A/hqdefault.jpg', featured: false },
    { id: 'yt-gQxetEWJhJg', title: 'Help Me Howard: Dr. Ron Richman Finds a Living Kidney Donor', outlet: 'PIX11', type: 'tv', href: yt('gQxetEWJhJg'), thumb: 'https://img.youtube.com/vi/gQxetEWJhJg/hqdefault.jpg', featured: false },
    { id: 'yt-ayufzKXUjAE', title: 'Help Me Howard: Rebecca Salame Needs a Bone Marrow Match', outlet: 'PIX11', type: 'tv', href: yt('ayufzKXUjAE'), thumb: 'https://img.youtube.com/vi/ayufzKXUjAE/hqdefault.jpg', featured: false },
    { id: 'yt-EBBlcr1IhrY', title: 'Help Me Howard: Alex Dwek Shares His Daughter\u2019s Story', outlet: 'PIX11', type: 'tv', href: yt('EBBlcr1IhrY'), thumb: 'https://img.youtube.com/vi/EBBlcr1IhrY/hqdefault.jpg', featured: false },
    { id: 'yt-Vte9KuQuMXs', title: 'Saving Lives on Oprah', outlet: 'Oprah', type: 'tv', href: yt('Vte9KuQuMXs'), thumb: 'https://img.youtube.com/vi/Vte9KuQuMXs/hqdefault.jpg', featured: false },
  ]
  const mapped = new Set(Object.values(CLIP_FOR_MEDIA_SLUG))
  for (const c of PRESS_CLIPS) {
    if (mapped.has(c.slug) || c.slug.startsWith('shoutoutmiami')) continue
    cards.push({ id: `press-${c.slug}`, title: c.title, outlet: c.outlet, type: 'article', href: `/media/press/${c.slug}`, thumb: c.image, featured: false })
  }
  const seen = new Set(cards.map((c) => c.thumb || ''))
  for (const e of EXTRA_TV) if (!seen.has(e.thumb || '')) cards.push(e)
  // Lauren (Nov 23): use real frames from the broadcasts instead of the cartoon title cards.
  const FRAME: Record<string, string> = {
    cPDufd_cEhA: 'hq3', '7wpjH3n4WkM': 'hq1', aVic2Qqg5QY: 'hq1', aguW8OjSI7A: 'hq2',
    gQxetEWJhJg: 'hq3', ayufzKXUjAE: 'hq2', EBBlcr1IhrY: 'hq3', Vte9KuQuMXs: 'hq2',
  }
  // Lauren (Dec 19): card crops that show the full headline / full faces.
  const CARD_CROP: [RegExp, string][] = [
    [/national-enquirer-readers-offer-to-donate-kidney/, '/images/media/ne-scarduzio-card.jpg'],
    [/from-advertiser-to-lifesaver/, '/images/media/jewish-week-card.jpg'],
    [/cosmopolitan-fun-fearless-female/, '/images/media/cosmo-card.jpg'],
    [/hi-magazine-lauren-finkelstein/, '/images/media/hi-card.jpg'],
  ]
  for (const c of cards) for (const [re, img] of CARD_CROP) if (c.thumb && re.test(c.thumb)) c.thumb = img
  for (const c of cards) {
    const m = c.thumb?.match(/img\.youtube\.com\/vi\/([A-Za-z0-9_-]{11})\/hqdefault\.jpg/)
    if (m && FRAME[m[1]]) c.thumb = `https://img.youtube.com/vi/${m[1]}/${FRAME[m[1]]}.jpg`
  }
  const byFeatured = (x: MediaCard, y: MediaCard) => Number(y.featured) - Number(x.featured) || Number(!!y.thumb) - Number(!!x.thumb)
  const SECTIONS = [
    { id: 'tv', label: 'On TV', title: 'Save One Person on television.', items: cards.filter((c) => c.type === 'tv').sort(byFeatured) },
    { id: 'celebrities', label: 'Celebrity Supporters', title: 'Stars who use their voice to save lives.', items: cards.filter((c) => c.type === 'video').sort(byFeatured) },
    { id: 'radio', label: 'Radio & Podcasts', title: 'On the radio and in podcasts.', items: cards.filter((c) => c.type === 'interview' || c.type === 'podcast').sort(byFeatured) },
    { id: 'articles', label: 'Articles', title: 'In newspapers and magazines.', items: cards.filter((c) => c.type === 'article').sort(byFeatured) },
  ].filter((sec) => sec.items.length > 0)
  const OUTLETS = ['PIX11', 'NY1 News', 'FOX 5', '1010 WINS', 'WWOR Radio', 'eHealth Radio', 'Tony Robbins Podcast', 'National Enquirer', 'Star Magazine', 'Cosmopolitan', 'Our Town', 'ShoutoutMiami', 'Voyage MIA', 'NYC Mayor\u2019s Office']

  return (
    <>
      <section className="media-hero">
        <div className="container media-hero-inner">
          <div className="media-hero-text">
            <div className="section-label">Press &amp; Media</div>
            <h1>Saving lives on TV, radio and in print.</h1>
            <p>
              For more than a decade, PIX11, NY1, FOX 5, 1010 WINS and more have shared Save One Person Alerts, and viewers have stepped up to become living kidney donors.
            </p>
            <div className="media-hero-btns">
              <a href="https://save-one-person-inc.kit.com/5c129162dc" className="btn btn-emerald">Free Living Kidney Donor Guide</a>
              <Link href="/media-alerts" className="btn btn-outline-navy">Get Our Weekly Alerts</Link>
            </div>
          </div>
          <div className="media-hero-video">
            <YouTubeFacade id="aVic2Qqg5QY" poster="https://i.ytimg.com/vi/aVic2Qqg5QY/hq1.jpg" title="PIX11 Unsung Hero: Lauren Finkelstein" />
            <div className="media-hero-caption">PIX11 names Lauren Finkelstein an Unsung Hero</div>
          </div>
        </div>
      </section>

      <div className="page-content">
        <div className="container">
          {cards.length === 0 ? (
            <div style={{ textAlign: 'center', padding: '80px 0', color: 'var(--muted)' }}>
              <p style={{ fontSize: 18 }}>Media features coming soon.</p>
            </div>
          ) : (
            <>
              <div className="media-asseen">
                <div className="section-label" style={{ textAlign: 'center', marginBottom: 16 }}>As Featured On</div>
                <div className="media-asseen-list">
                  {OUTLETS.map((o) => <span key={o}>{o}</span>)}
                </div>
              </div>

              <nav className="media-jump" aria-label="Media sections">
                {SECTIONS.map((sec) => (
                  <a key={sec.id} href={`#${sec.id}`}>{sec.label} <span>{sec.items.length}</span></a>
                ))}
              </nav>

              {SECTIONS.map((sec) => (
                <section key={sec.id} id={sec.id} className="media-section">
                  <div className="media-section-head">
                    <div className="section-label">{sec.label}</div>
                    <h2>{sec.title}</h2>
                  </div>
                  <div className="media-grid">
                    {sec.items.map((m) => <MediaCardView key={m.id} m={m} />)}
                  </div>
                </section>
              )).flatMap((el, i) => i === 0 ? [el, (
                <div key="guide" className="media-guide-band">
                  <div>
                    <div className="media-guide-kicker">Free guide</div>
                    <h3>How to Find a Living Kidney Donor</h3>
                    <p>Step-by-step help for patients and families: how to tell your story so the right person hears it.</p>
                  </div>
                  <a href="https://save-one-person-inc.kit.com/5c129162dc" className="btn btn-emerald">Get the Free Living Kidney Donor Guide</a>
                </div>
              )] : [el])}
            </>
          )}

          <div style={{ marginTop: 64, padding: 48, background: 'var(--secondary)', borderRadius: 'var(--r-3xl)', textAlign: 'center' }}>
            <div className="section-label">Media Inquiries</div>
            <h2 className="display" style={{ maxWidth: 600, margin: '16px auto 0' }}>Want to Feature Save One Person?</h2>
            <p style={{ marginTop: 24, fontSize: 17, color: 'var(--muted)', maxWidth: 560, margin: '24px auto 0' }}>
              Lauren Finkelstein is available for television, podcast, and media interviews. Contact us to discuss coverage.
            </p>
            <div style={{ marginTop: 32, display: 'flex', gap: 12, justifyContent: 'center', flexWrap: 'wrap' }}>
              <a href="/contact?subject=Media%20Inquiry" className="btn btn-emerald" style={{ padding: '14px 28px' }}>Media Inquiry</a>
            </div>
          </div>
        </div>
      </div>
    </>
  )
}
