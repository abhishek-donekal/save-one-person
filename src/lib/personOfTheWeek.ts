// The "Person of the Week" pop-up shown on every public page (src/components/ui/PersonOfTheWeekPopup.tsx).
// Updated every Monday by the Chief of Staff scheduled task — see ops/CHIEF_OF_STAFF.md.
// To change who is featured: edit these fields. `weekOf` must change each week so visitors see the new pop-up.
// Set `enabled: false` to turn the pop-up off.
export const PERSON_OF_THE_WEEK = {
  enabled: true,
  weekOf: '2026-12-14',
  name: 'Jeffrey Sorrell',
  headline: 'Jeff Sorrell needs a living kidney donor.',
  detail: 'Back on dialysis before sunrise, still going to work. Not his match? You can still donate on his behalf.',
  slug: 'jeffrey-sorrell',
  image: '/images/urgent/jeffrey.jpg',
}
