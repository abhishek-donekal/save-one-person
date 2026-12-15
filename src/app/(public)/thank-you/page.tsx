import { redirect } from 'next/navigation'

// Stripe donation link sends donors to /thank-you?gift=stripe&session_id=...
export default async function ThankYou({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = await searchParams
  const qs = new URLSearchParams()
  for (const [k, v] of Object.entries(sp)) if (typeof v === 'string') qs.set(k, v)
  redirect(`/thank-you/donation${qs.size ? `?${qs.toString()}` : ''}`)
}
