'use client'

import { useEffect } from 'react'

// Counts a completed gift in Google Analytics (once per checkout session).
export default function TrackGift() {
  useEffect(() => {
    try {
      const p = new URLSearchParams(window.location.search)
      const sid = p.get('session_id') || ''
      if (p.get('gift') !== 'stripe') return
      const key = `gift-tracked-${sid}`
      if (sid && window.localStorage.getItem(key)) return
      const g = (window as unknown as { gtag?: (...a: unknown[]) => void }).gtag
      g?.('event', 'donation_complete', { method: 'stripe', transaction_id: sid })
      if (sid) window.localStorage.setItem(key, '1')
    } catch {}
  }, [])
  return null
}
