'use client'
import { useState } from 'react'

// Shows a real video frame (not YouTube's title-card thumbnail) until the visitor presses play.
export default function YouTubeFacade({ id, poster, title }: { id: string; poster: string; title: string }) {
  const [play, setPlay] = useState(false)
  if (play) {
    return (
      <iframe
        src={`https://www.youtube-nocookie.com/embed/${id}?rel=0&autoplay=1`}
        title={title}
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
        allowFullScreen
      />
    )
  }
  return (
    <button type="button" onClick={() => setPlay(true)} aria-label={`Play: ${title}`}
      style={{ position: 'relative', display: 'block', width: '100%', aspectRatio: '16 / 9', border: 0, padding: 0, cursor: 'pointer', background: `#000 url(${poster}) center 35% / cover no-repeat` }}>
      <span aria-hidden="true" style={{ position: 'absolute', left: '50%', top: '50%', transform: 'translate(-50%,-50%)', width: 76, height: 54, borderRadius: 14, background: '#e62117', display: 'grid', placeItems: 'center', boxShadow: '0 6px 20px rgba(0,0,0,.35)' }}>
        <svg width="26" height="26" viewBox="0 0 24 24" fill="#fff"><path d="M8 5v14l11-7z" /></svg>
      </span>
    </button>
  )
}
