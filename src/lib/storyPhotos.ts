// Lauren (Dec 19): real photos of the people on Success Stories, not graphic cards.
// Frames from their own news / interview videos on the Save One Person YouTube channel.
export const STORY_PHOTOS: Record<string, string> = {
  'bonnie-larossa-saved-8-lives-kidney-swap': 'https://i.ytimg.com/vi/GCAg_vUkurc/hq3.jpg',
  'bonnie-watches-save-one-alert-on-pix11-and-enters-kidney-swap-program-8-lives-saved': 'https://i.ytimg.com/vi/GCAg_vUkurc/hq1.jpg',
  'sara-toffoli-gave-kidney-to-torrey-greene': 'https://i.ytimg.com/vi/8iHtJlBsGRk/hq3.jpg',
  'torrey-greene-life-saved-by-stranger-kidney': 'https://i.ytimg.com/vi/qraiOgtZkcI/hq2.jpg',
  'rebeccas-legacy-bone-marrow-kits-dmv': 'https://i.ytimg.com/vi/ayufzKXUjAE/hqdefault.jpg',
}
export function storyPhoto(slug: string | null | undefined, url: string | null | undefined) {
  return (slug && STORY_PHOTOS[slug]) || url || null
}
