// The "Person of the Week" pop-up shown on every public page (src/components/ui/PersonOfTheWeekPopup.tsx).
// Updated every Monday by the Chief of Staff scheduled task — see ops/CHIEF_OF_STAFF.md.
// To change who is featured: edit these fields. `weekOf` must change each week so visitors see the new pop-up.
// Set `enabled: false` to turn the pop-up off.
export const PERSON_OF_THE_WEEK = {
  enabled: true,
  weekOf: '2026-11-30-walker',
  name: 'Walker Danek',
  headline: '19-month-old Walker needs a living kidney donor.',
  detail: 'Stage 4 kidney disease. Any blood type can help. One person could be his Christmas miracle.',
  slug: 'walker-danek',
  image: '/images/urgent/walker-danek.jpg',
}
