'use client'

import { useEffect } from 'react'

// Counts a completed gift in Google Analytics and as a Google Ads (Ad Grant)
// "Donation completed (Stripe)" conversion, once per checkout session.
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
      g?.('event', 'conversion', { send_to: 'AW-599305263/dPntCIrrp80dEK_Y4p0C', transaction_id: sid })
      if (sid) window.localStorage.setItem(key, '1')
    } catch {}
  }, [])
  return null
}
