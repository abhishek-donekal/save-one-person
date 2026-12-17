import { seoTitle } from '@/lib/seoTitle'
import type { Metadata } from 'next'
import { cleanRow } from '@/lib/cleanText'
import { focusFor } from '@/lib/imageFocus'
import Image from 'next/image'
import Link from 'next/link'
import { notFound } from 'next/navigation'
import { createClient } from '@/lib/supabase/server'
import DonateCallout from '@/components/ui/DonateCallout'

interface Props {
  params: Promise<{ slug: string }>
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  const supabase = await createClient()
  const { data: raw } = await supabase
    .from('success_stories')
    .select('seo_title, seo_description, patient_name, title, story_text')
    .eq('slug', slug)
    .eq('published', true)
    .single()
  const data = raw && cleanRow(raw)

  return {
    title: seoTitle(data?.seo_title || data?.title, 'Success Story'),
    alternates: { canonical: `/success-stories/${slug}` },
    description:
      data?.seo_description ||
      (data?.story_text
        ? (() => {
            const t = String(data.story_text).replace(/\s+/g, ' ').trim()
            return t.length > 155 ? t.slice(0, t.lastIndexOf(' ', 152)) + '…' : t
          })()
        : data?.title || undefined),
  }
}

export default async function SuccessStoryPage({ params }: Props) {
  const { slug } = await params
  const supabase = await createClient()
  const { data: rawStory } = await supabase
    .from('success_stories')
    .select('*')
    .eq('slug', slug)
    .eq('published', true)
    .single()

  if (!rawStory) notFound()
  const story = cleanRow(rawStory)

  const paragraphs = story.story_text.split('\n\n').filter(Boolean)

  function youtubeId(url: string | null): string | null {
    if (!url) return null
    const m = url.match(/(?:youtube\.com\/(?:watch\?v=|embed\/|v\/)|youtu\.be\/)([A-Za-z0-9_-]{11})/)
    return m ? m[1] : null
  }
  const ytId = youtubeId(story.video_url)

  return (
    <>
      <div className="page-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Success Story</div>
          <h1 className="display-lg" style={{ fontSize: 'clamp(36px,6vw,72px)' }}>{story.title}</h1>
          {!/^unnamed/i.test(story.patient_name || '') && (
            <p style={{ marginTop: 16, fontSize: 18, color: 'rgba(255,255,255,0.65)' }}>
              {story.patient_name}
            </p>
          )}
        </div>
      </div>

      <div className="page-content">
        <div className="container-md">
          {ytId ? (
            <div style={{ borderRadius: 'var(--r-3xl)', overflow: 'hidden', marginBottom: 48, boxShadow: 'var(--shadow-soft)', aspectRatio: '16/9' }}>
              <iframe
                src={`https://www.youtube.com/embed/${ytId}`}
                title={story.title}
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
                style={{ width: '100%', height: '100%', border: 0 }}
              />
            </div>
          ) : story.image_url && (
            <div style={{ borderRadius: 'var(--r-3xl)', overflow: 'hidden', marginBottom: 48, boxShadow: 'var(--shadow-soft)' }}>
              <Image
                src={story.image_url}
                alt={/^unnamed/i.test(story.patient_name || '') ? story.title : story.patient_name}
                width={896}
                height={560}
                sizes="(max-width: 896px) 100vw, 896px"
                style={{ width: '100%', height: 'auto', maxHeight: 560, objectFit: 'cover', objectPosition: focusFor(story.image_url) }}
              />
            </div>
          )}

          {story.outcome && (
            <div style={{ background: '#dcfce7', border: '1px solid #bbf7d0', borderRadius: 'var(--r-2xl)', padding: '20px 24px', marginBottom: 40, display: 'flex', alignItems: 'flex-start', gap: 12 }}>
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#16a34a" strokeWidth="2" style={{ flexShrink: 0, marginTop: 2 }}>
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14" />
                <polyline points="22 4 12 14.01 9 11.01" />
              </svg>
              <p style={{ fontSize: 16, color: '#166534', lineHeight: 1.6 }}><strong>Outcome:</strong> {story.outcome}</p>
            </div>
          )}

          <div style={{ display: 'flex', flexDirection: 'column', gap: 24, fontSize: 18, lineHeight: 1.85, color: 'rgba(28,32,41,0.85)' }}>
            {paragraphs.map((para: string, i: number) => (
              <p key={i}>{para}</p>
            ))}
          </div>

          <div style={{ marginTop: 64, paddingTop: 48, borderTop: '1px solid var(--border)', display: 'flex', flexWrap: 'wrap', gap: 12, alignItems: 'center', justifyContent: 'space-between' }}>
            <Link href="/success-stories" style={{ fontSize: 14, fontWeight: 600, color: 'var(--muted)', display: 'flex', alignItems: 'center', gap: 6 }}>
              ← All Stories
            </Link>
            <div style={{ display: 'flex', gap: 8 }}>
              <a href="mailto:save1person1@gmail.com" className="btn btn-emerald" style={{ padding: '10px 20px', fontSize: 13 }}>Share Your Story</a>
              <Link
                href="/donate"
                className="btn btn-navy"
                style={{ padding: '10px 20px', fontSize: 13 }}
              >
                Donate
              </Link>
            </div>
          </div>
        </div>
      </div>
      <DonateCallout />
    </>
  )
}
