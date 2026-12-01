import type { Metadata } from 'next'
import Link from 'next/link'
import CopyPost from '@/components/ui/CopyPost'
import HowYouCanHelp from '@/components/ui/HowYouCanHelp'

const PATH = '/how-to-share-a-story'
const PAGE_URL = `https://www.saveonepersonnow.org${PATH}`

export const metadata: Metadata = {
  title: 'How to Share Someone’s Story: Ready-to-Copy Posts',
  description:
    'Help someone find a living kidney donor in one minute. Copy a ready-made post for Facebook, Instagram, X or a text message, and share a real story from Save One Person.',
  alternates: { canonical: PAGE_URL },
  openGraph: {
    title: 'How to Share Someone’s Story (Ready-to-Copy Posts)',
    description: 'One share could reach the person who saves a life. Copy a ready-made post and share it in one minute.',
    url: PAGE_URL,
  },
}

const link = { color: 'var(--emerald)', fontWeight: 600 } as const
const SITE = 'https://www.saveonepersonnow.org'

type Person = {
  key: string
  name: string
  intro: string
  url: string
  posts: { label: string; text: string }[]
}

// Real facts only, taken from each person's page on this site. Never a money ask for a patient.
const PEOPLE: Person[] = [
  {
    key: 'william',
    name: 'William Fritts, age 3',
    intro: 'William needs a living kidney donor with type O blood.',
    url: `${SITE}/help-william`,
    posts: [
      {
        label: 'Facebook',
        text: `Please read and share. 💛 William Fritts is 3 years old and needs a living kidney donor with type O blood.

You don't have to be his match to help: through a kidney swap (paired exchange), a willing donor can still help a child like William get a kidney. And sharing his story could reach the person who is his match.

Read William's story: ${SITE}/help-william

Saveonepersonnow.org`,
      },
      {
        label: 'Instagram',
        text: `3-year-old William Fritts needs a living kidney donor (type O blood). 💛 One share could reach the person who saves his life. Please share to your story.

Read William's story at Saveonepersonnow.org/help-william (link in bio)

#LivingDonor #KidneyDonor #OrganDonation #SaveOnePerson #ShareToSaveALife

Saveonepersonnow.org`,
      },
      {
        label: 'X (Twitter)',
        text: `3-year-old William Fritts needs a living kidney donor with type O blood. One share could reach his match. 💛 ${SITE}/help-william #LivingDonor`,
      },
      {
        label: 'Text message',
        text: `Hi! A 3-year-old boy named William needs a living kidney donor (type O blood). Could you read his story and pass it on? ${SITE}/help-william`,
      },
    ],
  },
  {
    key: 'gavin',
    name: 'Gavin Durham, age 13',
    intro: 'Gavin needs a living kidney donor who is 18 or older with blood type B or O.',
    url: `${SITE}/urgent-requests/gavin-durham`,
    posts: [
      {
        label: 'Facebook',
        text: `Please share. 💛 Gavin Durham is 13, from Randleman, North Carolina. FSGS has scarred both of his kidneys, and his doctors say he will need a transplant, likely within six months. His parents and aunt were tested, and none of them is a match.

Gavin needs a living kidney donor who is 18 or older with blood type B or O. His transplant team is at Duke Health, and his page links to Duke's free, confidential screening form.

Read Gavin's story: ${SITE}/urgent-requests/gavin-durham

Saveonepersonnow.org`,
      },
      {
        label: 'Instagram',
        text: `13-year-old Gavin Durham needs a living kidney donor: 18 or older, blood type B or O. 💛 His family wasn't a match. Could you be, or could someone you know? Please share to your story.

Read Gavin's story at Saveonepersonnow.org (link in bio)

#LivingDonor #KidneyDonor #OrganDonation #SaveOnePerson #ShareToSaveALife

Saveonepersonnow.org`,
      },
      {
        label: 'X (Twitter)',
        text: `13-year-old Gavin Durham needs a living kidney donor (18+, blood type B or O). His family wasn't a match. Please share. 💛 ${SITE}/urgent-requests/gavin-durham`,
      },
      {
        label: 'Text message',
        text: `Hi! A 13-year-old boy named Gavin needs a living kidney donor (18+, blood type B or O). His family wasn't a match. Could you read his story and pass it on? ${SITE}/urgent-requests/gavin-durham`,
      },
    ],
  },
]

const ANY_STORY: { label: string; text: string }[] = [
  {
    label: 'Facebook (any story)',
    text: `Please read and share. 💛 [NAME] needs a living [kidney] donor. One share could reach the person who saves a life.

Read [NAME]'s story: [LINK]

Saveonepersonnow.org`,
  },
  {
    label: 'Text message (any story)',
    text: `Hi! [NAME] needs a living [kidney] donor. Could you read the story and pass it on? [LINK]`,
  },
]

const TIPS: { title: string; body: React.ReactNode }[] = [
  { title: 'Share the story page, not just a photo.', body: 'The link lets people read the whole story and see how to get tested.' },
  { title: 'Add one line of your own.', body: 'A sentence like “I don’t know William, but I couldn’t scroll past this” makes people stop and read.' },
  { title: 'Ask three people directly.', body: 'A personal text to three friends often does more than a public post. Ask them to pass it on too.' },
  { title: 'Post in local groups.', body: 'Your church, school, neighborhood and work groups are full of people who want to help. Check each group’s rules first.' },
  { title: 'Share it again next week.', body: 'Most people miss any single post. Sharing again later reaches new people.' },
  {
    title: 'Only share stories that are already public.',
    body: (
      <>
        Every story on our <Link href="/urgent-requests" style={link}>Urgent Requests</Link> page is shared with the family’s permission.
        To post a new story for someone, please make sure the patient or family agrees first, then use{' '}
        <Link href="/urgent-requests/submit" style={link}>Post an Urgent Need</Link>.
      </>
    ),
  },
]

export default function HowToShareAStoryPage() {
  return (
    <>
      <div className="page-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Share to Save a Life</div>
          <h1 className="display-lg">How to Share Someone’s Story</h1>
          <p style={{ marginTop: 24, fontSize: 18, color: 'rgba(255,255,255,0.75)', lineHeight: 1.7, maxWidth: 720 }}>
            Many of our success stories began with one share. Pick a post below, tap <strong>Copy</strong>, and paste it
            into Facebook, Instagram, X or a text message. It takes about a minute.
          </p>
        </div>
      </div>

      <div className="page-content">
        <div className="container-md">
          <p style={{ fontSize: 17, lineHeight: 1.8, color: 'rgba(28,32,41,0.85)' }}>
            When <Link href="/success-stories/bonnie-watches-save-one-alert-on-pix11-and-enters-kidney-swap-program-8-lives-saved" style={link}>Bonnie saw a Save One Alert on PIX11</Link>,
            she entered a kidney swap program and helped save up to eight lives. The right person only has to see the story once.
            Your share could be how they see it.
          </p>

          {PEOPLE.map((p) => (
            <section key={p.key} id={p.key} style={{ marginTop: 48 }}>
              <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: 'clamp(24px, 4vw, 30px)', color: 'var(--navy)', lineHeight: 1.25 }}>Share {p.name}</h2>
              <p style={{ marginTop: 8, fontSize: 16, lineHeight: 1.7, color: 'rgba(28,32,41,0.8)' }}>
                {p.intro} <a href={p.url} style={link}>Read the full story →</a>
              </p>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 14, marginTop: 20 }}>
                {p.posts.map((post) => (
                  <CopyPost key={post.label} label={post.label} text={post.text} />
                ))}
              </div>
            </section>
          ))}

          <section id="any-story" style={{ marginTop: 48 }}>
            <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: 'clamp(24px, 4vw, 30px)', color: 'var(--navy)', lineHeight: 1.25 }}>Share any story</h2>
            <p style={{ marginTop: 8, fontSize: 16, lineHeight: 1.7, color: 'rgba(28,32,41,0.8)' }}>
              Find a person on our <Link href="/urgent-requests" style={link}>Urgent Requests</Link> page, copy the link to their story,
              and fill in the words in [brackets].
            </p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14, marginTop: 20 }}>
              {ANY_STORY.map((post) => (
                <CopyPost key={post.label} label={post.label} text={post.text} />
              ))}
            </div>
          </section>

          <section style={{ marginTop: 48 }}>
            <h2 style={{ fontFamily: "'Fraunces', serif", fontSize: 'clamp(24px, 4vw, 30px)', color: 'var(--navy)', lineHeight: 1.25 }}>Tips that help a story travel</h2>
            <ol style={{ marginTop: 16, paddingLeft: 22, display: 'flex', flexDirection: 'column', gap: 12, fontSize: 16, lineHeight: 1.75, color: 'rgba(28,32,41,0.85)' }}>
              {TIPS.map((t) => (
                <li key={t.title}><strong>{t.title}</strong> {t.body}</li>
              ))}
            </ol>
          </section>

          <p style={{ marginTop: 32, fontSize: 14, color: 'var(--muted)', lineHeight: 1.7 }}>
            Wondering whether you could be a donor yourself? Read{' '}
            <Link href="/blog/not-a-match-you-can-still-help-paired-kidney-exchange" style={link}>Not a Match? You Can Still Help</Link>,{' '}
            <Link href="/living-kidney-donation-myths-facts" style={link}>Myth vs Fact: Living Kidney Donation</Link> and our{' '}
            <Link href="/faq" style={link}>FAQ</Link>. For medical questions, please talk to a transplant center.
          </p>

          <HowYouCanHelp shareUrl={PAGE_URL} shareText="One share could save a life. Here's how to share someone's story in one minute:" showDonate={false} />
        </div>
      </div>
    </>
  )
}
