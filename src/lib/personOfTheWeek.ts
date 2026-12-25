// The "Person of the Week" pop-up shown on every public page (src/components/ui/PersonOfTheWeekPopup.tsx).
// Updated every Monday by the Chief of Staff scheduled task — see ops/CHIEF_OF_STAFF.md.
// To change who is featured: edit these fields. `weekOf` must change each week so visitors see the new pop-up.
// Set `enabled: false` to turn the pop-up off.
export const PERSON_OF_THE_WEEK = {
  enabled: true,
  weekOf: '2026-12-18',
  name: 'Riyanshi Das',
  headline: '12-year-old Riyanshi Das needs a living kidney donor.',
  detail: 'Both of her kidneys are failing. Not her match? You can still donate on her behalf through the National Kidney Registry.',
  slug: 'riyanshi-das',
  image: '/images/urgent/riyanshi-das.jpg',
}
