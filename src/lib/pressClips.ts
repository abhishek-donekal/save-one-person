// Print press clippings from Lauren's "press" file (Desktop/Save One Person Folder/press.pdf).
// Shown in the Articles section of /media, each with its own page at /media/press/[slug].
export type PressClip = {
  slug: string
  title: string
  outlet: string
  date: string | null
  image: string
  w: number
  h: number
  summary: string[]
  link?: string // original online article, when there is one
}

export const PRESS_CLIPS: PressClip[] = [
  {
    // Lauren (Dec 19): her real ShoutoutMiami interview, condensed (no ad blanks). Full piece linked.
    slug: 'shoutoutmiami-meet-lauren-finkelstein',
    title: 'Meet Lauren Finkelstein, Founder of Save One Person',
    outlet: 'ShoutoutMiami',
    date: 'March 22, 2023',
    image: 'https://cdn.shoutoutmiami.com/wp-content/uploads/2023/03/c-PersonalLaurenFinkelstein__lauren_1677639826960.jpg',
    w: 890,
    h: 1000,
    link: 'https://shoutoutmiami.com/meet-lauren-finkelstein-founder-saveoneperson-org/',
    summary: [
      'Shoutout Miami sat down with Lauren Finkelstein to talk about how she gets big things done, why she started Save One Person, and the lives it has helped save.',
      'Her secret for tackling what looks impossible: don\u2019t stare at the whole mountain. Take the next step, then the next one, and give every project a deadline.',
      'Lauren told the story of Stuart Zimmer, who found a living kidney donor after a Save One Alert aired on 1010 WINS; an 11-year-old girl from Israel who was matched with a stranger in England who read an alert online; and Bonnie, who saw a PIX11 story, stepped forward and set off a kidney swap that saved 8 lives.',
      'She started Save One Person after coming close to a suicide bombing in Israel. Her mentor, Rabbi Simon Jacobson, told her to use her worldly skills to make the world better, so the TV promotion producer began using the media to save lives. Tony Robbins and his team later helped her grow it, including her weekly videos on preventing and reversing disease.',
      'Her dream: just five minutes a day on every media outlet in the world to save a life.',
    ],
  },
  {
    slug: 'national-enquirer-man-saved-by-a-total-stranger',
    title: 'Man Dying of Kidney Disease Saved by a Total Stranger',
    outlet: 'National Enquirer',
    date: 'September 25, 2006',
    image: '/images/press/national-enquirer-man-saved-by-a-total-stranger.jpg',
    w: 1159,
    h: 1408,
    summary: [
      'John Schouten, a 49-year-old New Jersey man working for the U.S. Army, had spent two years on dialysis and had no relatives who could donate. Tami Brody of Oklahoma read about him through Save One Person and gave him her kidney.',
      'The National Enquirer told the story of how Lauren Finkelstein started Save 1 Person after narrowly missing a suicide bombing in Israel, and asked its readers to help other patients find donors.',
    ],
  },
  {
    slug: 'national-enquirer-readers-offer-to-donate-kidney',
    title: 'Dozens of Enquirer Readers Offer to Donate Kidney to Stranger',
    outlet: 'National Enquirer',
    date: null,
    image: '/images/press/national-enquirer-readers-offer-to-donate-kidney.jpg',
    w: 1219,
    h: 1588,
    summary: [
      'After the National Enquirer shared a Save One Person story, dozens of readers stepped forward offering to become living kidney donors for a stranger.',
    ],
  },
  {
    slug: 'star-magazine-harrison-leonardo',
    title: 'Star Magazine Asks 10 Million Readers to Help 2-Year-Old Harrison Leonardo',
    outlet: 'Star Magazine',
    date: null,
    image: '/images/press/star-magazine-harrison-leonardo.jpg',
    w: 1123,
    h: 1542,
    summary: [
      'Star Magazine\u2019s editor-in-chief used his "Hello Readers!" letter to tell 10 million readers about Harrison Leonardo, a 2-year-old fighting leukemia who needed a bone marrow transplant. He learned about Harrison from Save One Person.',
    ],
  },
  {
    slug: 'from-advertiser-to-lifesaver',
    title: 'From Advertiser to Lifesaver',
    outlet: 'The Jewish Week',
    date: null,
    image: '/images/press/from-advertiser-to-lifesaver.jpg',
    w: 687,
    h: 1560,
    summary: [
      'A profile of Lauren Finkelstein, the former TV producer who turned her media skills into a way to find living donors, and of Hershey Fellig, a Los Angeles man waiting for a kidney whose donor was later found through Save One Person.',
    ],
  },
  {
    slug: 'hi-magazine-lauren-finkelstein-the-rescuer',
    title: 'Lauren Finkelstein: The Rescuer',
    outlet: 'Hi Magazine (Arabic)',
    date: null,
    image: '/images/press/hi-magazine-lauren-finkelstein-the-rescuer.jpg',
    w: 1129,
    h: 1458,
    summary: [
      'An Arabic-language magazine profile of Lauren Finkelstein and Save One Person, which connects people in need with people around the world who want to help.',
    ],
  },
  {
    slug: 'cosmopolitan-fun-fearless-female',
    title: 'Cosmopolitan\u2019s Fun Fearless Females: Lauren Finkelstein',
    outlet: 'Cosmopolitan',
    date: null,
    image: '/images/press/cosmopolitan-fun-fearless-female.jpg',
    w: 357,
    h: 688,
    summary: [
      'Cosmopolitan named Lauren Finkelstein one of its "Fun Fearless Females" for starting Save One Person after she was nearly caught in a suicide bombing in Israel in August 2001.',
    ],
  },
  {
    slug: 'suburban-life-ways-to-help-after-sept-11',
    title: 'Ways to Help Following Sept. 11',
    outlet: 'Suburban Life',
    date: 'September 19, 2002',
    image: '/images/press/suburban-life-ways-to-help-after-sept-11.jpg',
    w: 1047,
    h: 1378,
    summary: [
      'A Suburban Life op-ed pointed readers to Save One Person\u2019s project for the five children of Firefighter Hector Tirado Jr. of Engine Company 23, who gave his life rescuing World Trade Center victims.',
    ],
  },
]

// Existing /media entries that are the same story as a clipping: show the real clipping on that page.
export const CLIP_FOR_MEDIA_SLUG: Record<string, string> = {
  'national-enquirer-reports-on-our-kidney-match': 'national-enquirer-man-saved-by-a-total-stranger',
}
