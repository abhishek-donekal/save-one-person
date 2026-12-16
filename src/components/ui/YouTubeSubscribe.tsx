const YT_SUBSCRIBE_URL = 'https://www.youtube.com/@SavePerson1?sub_confirmation=1'

/** Red "Subscribe on YouTube" band. Every subscriber helps a story reach the right stranger. */
export default function YouTubeSubscribe({ compact = false }: { compact?: boolean }) {
  return (
    <div
      style={{
        background: '#fff5f5',
        border: '2px solid #ff0000',
        borderRadius: 16,
        padding: compact ? '18px 20px' : '28px 24px',
        textAlign: 'center',
        maxWidth: 720,
        margin: compact ? '24px auto 0' : '0 auto',
      }}
    >
      <p style={{ fontFamily: "'Fraunces', serif", fontSize: compact ? 20 : 26, fontWeight: 700, color: 'var(--navy, #0e1d44)', margin: '0 0 8px' }}>
        Watch the stories that save lives
      </p>
      <p style={{ fontSize: 16, lineHeight: 1.6, color: 'var(--muted, #555)', margin: '0 0 16px' }}>
        Every subscriber helps someone who needs a living kidney donor reach more people. It&apos;s free.
      </p>
      <a
        href={YT_SUBSCRIBE_URL}
        target="_blank"
        rel="noopener noreferrer"
        style={{ display: 'inline-flex', alignItems: 'center', gap: 10, background: '#ff0000', color: '#fff', fontWeight: 700, fontSize: 17, padding: '14px 28px', borderRadius: 999, textDecoration: 'none' }}
      >
        <span aria-hidden="true">▶</span> Subscribe on YouTube
      </a>
    </div>
  )
}
