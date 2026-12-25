// Save One Alert breaking-news videos, newest first. Shown on /save-one-alerts,
// at the top of each person's /urgent-requests/[slug] page, and on the homepage.
// Add each new newsroom alert to the TOP of this list.
export type SaveOneAlert = {
  slug: string // matches the /urgent-requests/[slug] page
  name: string
  headline: string
  date: string
  video: string
  poster: string
  helpUrl: string
  helpLabel: string
}

export const SAVE_ONE_ALERTS: SaveOneAlert[] = [
  {
    slug: 'riyanshi-das',
    name: 'Riyanshi Das',
    headline: '12-year-old Riyanshi Das needs a living kidney donor',
    date: 'December 18, 2026',
    video: '/social/2026-12-18/riyanshi-alert-follow.mp4',
    poster: '/images/alerts/riyanshi-das.jpg',
    helpUrl: 'https://nkr.org/KKP525',
    helpLabel: 'Get screened: nkr.org/KKP525',
  },
  {
    slug: 'james-ellsworth',
    name: 'James Ellsworth',
    headline: 'River guide James Ellsworth, 58, needs a living kidney donor',
    date: 'December 16, 2026',
    video: '/social/2026-12-16/james-ellsworth-alert.mp4',
    poster: '/images/alerts/james-ellsworth.jpg',
    helpUrl: 'https://nkr.org/XCV289',
    helpLabel: 'Get screened: nkr.org/XCV289',
  },
  {
    slug: 'zhong-lin-lu-n43371',
    name: 'Professor Zhong-Lin Lu',
    headline: 'An NYU professor needs a living kidney donor',
    date: 'December 15, 2026',
    video: '/social/dramas/lu-breaking-news.mp4',
    poster: '/images/alerts/zhong-lin-lu.jpg',
    helpUrl: 'https://nkr.org/EFB886',
    helpLabel: 'Get screened: nkr.org/EFB886',
  },
  {
    slug: 'jeffrey-sorrell',
    name: 'Jeffrey Sorrell',
    headline: 'Not a match? You can still save Jeffrey Sorrell',
    date: 'December 14, 2026',
    video: '/social/dramas/potw-jeff-voice.mp4',
    poster: '/images/alerts/jeffrey-sorrell.jpg',
    helpUrl: 'https://nkr.org/WAF939',
    helpLabel: 'Get screened: nkr.org/WAF939',
  },
  {
    slug: 'mason-burke',
    name: 'Mason Burke',
    headline: '2-year-old Mason Burke needs a living kidney donor',
    date: 'December 7, 2026',
    video: '/social/dramas/potw-mason-breaking-m.mp4',
    poster: '/images/alerts/mason-burke.jpg',
    helpUrl: '/urgent-requests/mason-burke',
    helpLabel: 'How to help Mason',
  },
  {
    slug: 'walker-danek',
    name: 'Walker Danek',
    headline: '19-month-old Walker Danek needs a living kidney donor',
    date: 'December 3, 2026',
    video: '/social/dramas/walker-breaking-news-2026-12-03.mp4',
    poster: '/images/alerts/walker-danek.jpg',
    helpUrl: '/urgent-requests/walker-danek',
    helpLabel: 'How to help Walker',
  },
  {
    slug: 'help-william-find-a-living-kidney-donor',
    name: 'William Fritts',
    headline: 'William Fritts needs a living kidney donor',
    date: 'November 26, 2026',
    video: '/social/dramas/william-breaking-news.mp4',
    poster: '/images/alerts/william.jpg',
    helpUrl: '/help-william',
    helpLabel: 'How to help William',
  },
]

export function alertFor(slug: string) {
  return SAVE_ONE_ALERTS.find((a) => a.slug === slug)
}
