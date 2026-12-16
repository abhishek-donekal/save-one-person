import type { Metadata } from 'next'
import Link from 'next/link'
import Image from 'next/image'
import TrackGift from './TrackGift'
import YouTubeSubscribe from '@/components/ui/YouTubeSubscribe'

export const metadata: Metadata = {
  title: 'Thank You for Your Gift',
  robots: { index: false, follow: false },
}

export default function DonationThanks() {
  return (
    <div className="page-content">
      <div className="container" style={{ maxWidth: 680, textAlign: 'center', padding: '56px 16px' }}>
        <TrackGift />
        <Image src="/images/save-one-person-heart-logo.png" alt="Save One Person" width={140} height={140} style={{ margin: '0 auto 20px', height: 'auto' }} />
        <div className="section-label section-label-soft">Thank you</div>
        <h1 className="display-lg" style={{ margin: '10px 0 16px' }}>Thank you for <em>your gift</em></h1>
        <p style={{ fontSize: 18, lineHeight: 1.7, color: 'var(--muted)' }}>
          Your gift helps Save One Person share the stories of people who need a living kidney donor or a medical
          miracle, on TV, radio and social media. You&rsquo;ll get an email receipt for your records.
        </p>
        <p style={{ fontSize: 15, lineHeight: 1.7, color: 'var(--muted)', marginTop: 12 }}>
          Save One Person is a 501(c)(3) nonprofit. Questions? Write to{' '}
          <a href="mailto:save1person1@gmail.com" style={{ color: 'var(--emerald)', fontWeight: 700 }}>save1person1@gmail.com</a>.
        </p>
        <div style={{ display: 'flex', gap: 12, justifyContent: 'center', flexWrap: 'wrap', marginTop: 28 }}>
          <Link href="/urgent-requests" className="btn btn-emerald">Meet the people we&rsquo;re helping</Link>
          <Link href="/honor-card" className="btn btn-outline">Make an honor card</Link>
        </div>
        <YouTubeSubscribe compact />
      </div>
    </div>
  )
}
