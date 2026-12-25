// One-step donations through the Save One Person (saveoneperson.org) Stripe account.
// Payment link: "Donate to Save One Person", customer chooses amount, $5 minimum.
export const STRIPE_DONATE_URL = 'https://donate.stripe.com/6oUcMX8a4eFgfjfgtP3F600'
export const MIN_DONATION = 5

export function stripeDonateUrl(amount?: number): string {
  if (!amount || amount < MIN_DONATION) return STRIPE_DONATE_URL
  return `${STRIPE_DONATE_URL}?__prefilled_amount=${Math.round(amount * 100)}`
}
