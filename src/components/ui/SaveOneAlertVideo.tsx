import Link from 'next/link'
import type { SaveOneAlert } from '@/lib/saveOneAlerts'

const isExternal = (u: string) => /^https?:/.test(u)

// One breaking-news alert: the vertical video, who it's for, and how to help.
export default function SaveOneAlertVideo({ a, showStoryLink = true }: { a: SaveOneAlert; showStoryLink?: boolean }) {
  return (
    <article style={{ background: '#0a1c40', borderRadius: 22, overflow: 'hidden', boxShadow: '0 10px 30px rgba(10,28,64,0.18)', display: 'flex', flexDirection: 'column' }}>
      <div style={{ background: '#dc2626', color: '#fff', fontWeight: 800, fontSize: 13, letterSpacing: '0.08em', padding: '8px 14px', textAlign: 'center' }}>
        🚨 SAVE ONE PERSON ALERT · {a.date}
      </div>
      <video
        src={a.video}
        poster={a.poster}
        controls
        playsInline
        preload="none"
        style={{ width: '100%', aspectRatio: '9 / 16', background: '#000', display: 'block', objectFit: 'contain' }}
      />
      <div style={{ padding: '16px 18px 20px', color: '#fff', display: 'flex', flexDirection: 'column', gap: 10, flex: 1 }}>
        <h3 style={{ fontSize: 19, lineHeight: 1.3, margin: 0, color: '#fff' }}>{a.headline}</h3>
        <a
          href={a.helpUrl}
          {...(isExternal(a.helpUrl) ? { target: '_blank', rel: 'noopener noreferrer' } : {})}
          style={{ marginTop: 'auto', background: '#ffd23f', color: '#0a1c40', fontWeight: 800, textAlign: 'center', padding: '12px 14px', borderRadius: 999, textDecoration: 'none' }}
        >
          {a.helpLabel}
        </a>
        {showStoryLink && (
          <Link href={`/urgent-requests/${a.slug}`} style={{ color: '#fff', textAlign: 'center', fontSize: 14, fontWeight: 600, textDecoration: 'underline' }}>
            Read {a.name}&apos;s story
          </Link>
        )}
      </div>
    </article>
  )
}
