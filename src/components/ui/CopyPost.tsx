'use client'

import { useState } from 'react'

/** A ready-to-copy social post with a one-tap "Copy" button. */
export default function CopyPost({ label, text }: { label: string; text: string }) {
  const [copied, setCopied] = useState(false)

  async function copy() {
    try {
      await navigator.clipboard.writeText(text)
    } catch {
      // Older browsers: fall back to a hidden textarea.
      const ta = document.createElement('textarea')
      ta.value = text
      ta.style.position = 'fixed'
      ta.style.opacity = '0'
      document.body.appendChild(ta)
      ta.select()
      try { document.execCommand('copy') } catch { /* ignore */ }
      document.body.removeChild(ta)
    }
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  return (
    <div style={{ background: 'var(--white)', border: '1.5px solid var(--border)', borderRadius: 'var(--r-2xl)', padding: 'clamp(16px, 4vw, 24px)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 12, flexWrap: 'wrap' }}>
        <div style={{ fontSize: 11, fontWeight: 700, letterSpacing: '0.16em', textTransform: 'uppercase', color: 'var(--emerald)' }}>{label}</div>
        <button
          type="button"
          onClick={copy}
          className="btn btn-emerald"
          style={{ padding: '8px 18px', fontSize: 13 }}
          aria-label={`Copy the ${label} post`}
        >
          {copied ? 'Copied ✓' : 'Copy'}
        </button>
      </div>
      <p style={{ marginTop: 12, fontSize: 15, lineHeight: 1.75, color: 'rgba(28,32,41,0.85)', whiteSpace: 'pre-wrap', overflowWrap: 'anywhere' }}>{text}</p>
    </div>
  )
}
