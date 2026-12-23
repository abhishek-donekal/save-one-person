// Blog posts stored in the code (added weekly by the Chief of Staff growth task — see ops/growth-log.md).
// Posts created in the admin (Supabase `blog_posts` table) are shown too; both lists are merged on /blog.
//
// `content` format (same as admin posts): paragraphs separated by a blank line.
// "## " = heading, "### " = sub-heading, lines starting "- " = bullet list, **bold**, [link text](/path).

export interface StaticBlogPost {
  id: string
  slug: string
  title: string
  seo_title: string
  seo_description: string
  excerpt: string
  featured_image_url: string
  image_alt: string
  author: string
  category: string
  published_at: string
  tags: string[]
  /** Page people should share from the "How you can help" box (defaults to the post itself). */
  share_url?: string
  share_text: string
  /** false on posts about William: his ask is a living donor, never money. */
  show_donate: boolean
  /** Related pages linked under the post. */
  related: { href: string; label: string }[]
  content: string
}

export const STATIC_BLOG_POSTS: StaticBlogPost[] = [
  {
    id: 'static-2026-12-22-health-hacks-new-year',
    slug: 'free-health-hacks-for-the-new-year',
    title: '7 Free Health Hacks for the New Year (and One That Can Save a Life)',
    seo_title: '7 Free Health Hacks for the New Year: Simple Daily Habits',
    seo_description:
      'Seven free, simple health hacks to start the new year: slow breathing, water, sprouts, crunchy snacks, daily movement, sunrise walks and a green smoothie. Personal tips, not medical advice.',
    excerpt:
      'No gym, no pills, no cost. Seven small habits from Lauren’s Health Hacks videos that you can start this week, plus the one habit that could help someone stay alive.',
    featured_image_url: '/images/newsletter/nl-health-hack-breath.jpg',
    image_alt: 'Lauren Finkelstein, founder of Save One Person, in her Health Hack video "The Power of Breath"',
    author: 'Save One Person',
    category: 'Health Hacks',
    published_at: '2026-12-22T12:00:00-05:00',
    tags: ['Health Hacks', 'New Year health', 'Healthy habits', 'Stress relief', 'Healthy snacks', 'Living kidney donor'],
    share_text: '7 free health hacks for the new year, and one that can save a life:',
    show_donate: true,
    related: [
      { href: '/health-hacks', label: 'Watch all of Lauren’s Health Hacks videos' },
      { href: '/health/how-to-reduce-stress', label: 'How to avoid stress: 7 simple ways' },
      { href: '/health/healthy-smoothie-recipes', label: 'Healthy smoothie recipes' },
      { href: '/health/how-much-water-should-i-drink-a-day', label: 'How much water should I drink a day?' },
      { href: '/urgent-requests', label: 'Who needs a living kidney donor this week' },
    ],
    content: `New year, new you? You don’t need a gym membership, a cleanse kit or a cabinet full of pills. Some of the best things you can do for your body are free, and you can start them this week.

These seven come from Lauren Finkelstein’s short [Health Hacks videos](/health-hacks) and the friends she has learned from along the way. They are personal tips, not medical advice. Please check with your doctor before you make big changes, especially if you have kidney disease or another health condition.

## 1. Take one slow breath

It sounds too simple to matter. In her video **The Power of Breath**, Lauren asks you to do just that: stop and breathe.

**Try it:** breathe in through your nose for a count of four, then breathe out even slower. A few slow breaths tell your body it is safe. Do it at a red light, before a hard phone call, or before bed.

More free ways to calm down: [How to avoid stress: 7 simple ways](/health/how-to-reduce-stress).

## 2. Start your morning with a glass of water

Before coffee, before breakfast: one glass of water. Water helps every part of your body work, including your kidneys, which filter your blood every day.

**How much?** U.S. health experts say adult women need about 11.5 cups of fluid a day and men about 15.5 cups, from all drinks and foods together. Pale yellow urine usually means you are drinking enough. (If you have kidney disease, follow your care team’s advice on fluids.)

Watch Lauren’s video and read the simple guide: [How much water should I drink a day?](/health/how-much-water-should-i-drink-a-day)

## 3. Grow your own sprouts

In **Stop Paying $5 for Sprouts**, Lauren shows how to grow them at home. Sunflower and other sprouts are living foods you can grow right on your kitchen counter, and they cost a lot less than the little box at the store.

Toss them on a salad, a sandwich or a bowl of soup. More ideas: [Foods that help you live longer](/health/foods-that-help-you-live-longer).

## 4. Swap the chips for a crunchy snack you make

If you reach for chips in the afternoon, you are not alone. Lauren’s video **Stop Buying Chips** shows crunchy, healthy snacks you can make instead from vegetables, nuts and seeds.

Our friend, nutritionist Dr. Lisa Young, PhD, RDN, has a simple portion tip for nuts: about one ounce, roughly 23 almonds. Small swaps add up. Nuts instead of chips. A bean burger instead of a hamburger. A colorful salad instead of fried sides.

See her favorites: [Heart healthy foods](/health/heart-healthy-foods).

## 5. Move a little, every day

Daily movement matters more than hard workouts. Walking, stretching, dancing in the kitchen, or bouncing on a small trampoline, called a rebounder, which Lauren talks about in **Bounce to Better Health**.

Pick the one you will actually do, and do it every day.

## 6. Go outside and watch the sunrise

Lauren asks a simple question in one of her videos: **When was the last time you watched a sunrise?** A short walk, your backyard, the first light of the morning. Time in nature is one of the quickest ways to quiet your mind.

## 7. Trade your coffee for a green smoothie (once in a while)

Carolyn Marin, who runs the kitchen at the Ann Wigmore Institute, makes a green smoothie she drinks instead of morning coffee:

- Soak 2 tablespoons of chia seeds in 1 cup of water for 4 hours.
- Blend with 2 stalks of celery, a bit of ginger, 1 to 3 cups of berries and 2 cups of baby greens.

No added sugar and no powders. More recipes: [Healthy smoothie recipes](/health/healthy-smoothie-recipes).

## The health hack that can save a life

Here is one more habit, and it may be the most powerful of all: **help someone else.** Doing something kind for another person takes you out of your own worries. It is one of the best stress relievers there is.

Right now, people are waiting for a living kidney donor. Two of them:

- **William Fritts** is 3 years old. He has end-stage kidney disease and does 10 hours of dialysis every night. His family has been told a living donor may be his best chance. [Read William’s story](/help-william).
- **Riyanshi Das** is 12, a 7th grader in Georgia who loves to laugh, read and do crafts. She has FSGS, a rare condition that scars the kidneys, and both of her kidneys are failing. "I want to go back to my normal life," she says, "where I can roam around with my friends, play tennis with them, play pickleball..." [Read Riyanshi’s story](/urgent-requests/riyanshi-das).

You don’t have to be their match to help. Through a [paired kidney exchange](/blog/not-a-match-you-can-still-help-paired-kidney-exchange), a donor who isn’t a match can still help someone get a kidney. And anyone can share a story. It takes one minute. The person who saves William or Riyanshi might be one share away.

Healthy habits help you live a longer, better life. Sharing a story can help someone else have a life at all.

**Enough talk. Let’s save one.**`,
  },
  {
    id: 'static-2026-12-20-future-of-organ-donation',
    slug: 'future-of-organ-donation-printed-organs-pig-kidneys-living-donors',
    title: 'The Future of Organ Donation Is Coming. Here’s Why Living Kidney Donors Still Matter Today',
    seo_title: 'Printed Organs, Pig Kidneys and Living Kidney Donors',
    seo_description:
      '3D-printed organs and gene-edited pig kidneys are on the way. Here is where they stand in 2026, and why a living kidney donor is still the miracle that works today.',
    excerpt:
      'Scientists are printing kidney tissue and testing gene-edited pig kidneys in people. Here is what is real, what is still years away, and how you can help someone who needs a living kidney donor right now.',
    featured_image_url: 'https://i.ytimg.com/vi/GCAg_vUkurc/hq3.jpg',
    image_alt: 'Bonnie LaRossa, whose kidney swap helped save 8 lives after she saw a Save One Alert on PIX11',
    author: 'Save One Person',
    category: 'Living Donation',
    published_at: '2026-12-20T09:00:00-05:00',
    tags: ['Future of organ donation', '3D-printed organs', 'Pig kidney', 'Xenotransplant', 'Paired kidney exchange', 'Living kidney donor'],
    share_text: 'Printed organs and pig kidneys are coming. Until then, a living kidney donor is the miracle that works today:',
    show_donate: true,
    related: [
      { href: '/urgent-requests', label: 'Who needs a living kidney donor this week' },
      { href: '/blog/not-a-match-you-can-still-help-paired-kidney-exchange', label: 'Not a match? How a kidney swap still helps' },
      { href: '/blog/how-living-kidney-donation-works', label: 'How living kidney donation works, step by step' },
      { href: '/become-a-donor', label: 'Join our living kidney donor list' },
    ],
    content: `More than 90,000 people in the U.S. are waiting for a kidney right now, and about 12 of them die every day while they wait. Science is racing to change that. Here are three things happening right now, and what each one means for someone who needs a **living kidney donor** today.

## 1. Printing organs on demand

A U.S. government health agency, ARPA-H, runs a program called PRINT. Its goal sounds like science fiction: 3D-print a new kidney, liver or heart from a patient’s own cells, so it matches their body and they don’t need anti-rejection drugs for life.

Teams are already at work. In January 2026, the Wake Forest Institute for Regenerative Medicine received an award of up to $24.8 million over five years to bioprint kidney tissue that can help failing kidneys work better. Other teams are working on printed livers and on the special "inks" that keep living cells alive.

**What it means today:** it is real and it is coming, but it is still years away from patients. It can’t help someone who needs a kidney this year.

## 2. Pig kidneys that work in people

Scientists can now edit the genes of specially raised pigs so their kidneys are less likely to be rejected by a human body.

- In November 2026, Mass General Brigham and eGenesis announced that a 58-year-old woman had lived more than a year without dialysis after receiving a gene-edited pig kidney, a first.
- Tim Andrews lived for about a year with a pig kidney and then, in January 2026, received a human kidney.
- Clinical trials have started at hospitals including NYU Langone. Experts at the National Kidney Foundation hope the treatment could be approved within 5 to 10 years.

**What it means today:** huge hope for the future, especially for people who may never find a match. For now, it is only available in trials.

## 3. Kidney swaps: help that works right now

Here is the part that saves lives today. Many people have a family member or friend who wants to give them a kidney but isn’t a match. Through **paired exchange**, a "kidney swap," that donor gives to a stranger who does match, and the patient gets a kidney from someone else’s donor. One generous person can start a chain that saves several lives.

The National Kidney Registry runs the biggest swap network in the country and is part of close to a third of all living-donor kidney transplants in the U.S.

That is how Bonnie LaRossa’s story went. She saw a Save One Alert on PIX11, entered a kidney swap, and 8 lives were saved. [Read Bonnie’s story](/success-stories).

## The bottom line

Printed organs and pig kidneys are the future. A living kidney donor is the miracle that works today, and living-donor kidneys often come sooner and last longer.

**How you can help right now:**

- See who needs a living kidney donor this week: [Urgent Requests](/urgent-requests)
- You don’t have to be a match to help. Share a story. The right person may be one share away.

**Enough talk. Let’s save one.**

## Sources

- [ARPA-H PRINT program](https://arpa-h.gov/explore-funding/programs/print)
- [Wake Forest PRINT award, January 2026](https://newsroom.wakehealth.edu/news-releases/2026/01/arpa-h-print-program-supports-wfirm-led-award)
- [American College of Surgeons: two pig kidney milestones, December 2026](https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/december-1-2026-issue/kidney-xenotransplantation-reaches-two-major-clinical-milestones/)
- [Tim Andrews case report](https://eurekalert.org/news-releases/1142310)
- [National Kidney Foundation: pig kidney transplants explained](https://www.kidney.org/news-stories/pig-kidney-transplants-humans-xenotransplantation-explained-experts)
- [NYU Langone: first trial surgery](https://nyulangone.org/news/first-gene-edited-pig-kidney-transplant-clinical-trial-begins-nyu-langone-health)
- [UAB: the National Kidney Registry’s share of living-donor transplants](https://www.uab.edu/news/health-medicine/uab-performs-first-national-kidney-registry-transplants-in-alabama)`,
  },
  {
    id: 'static-2026-12-15-lauren-media-journey',
    slug: 'lauren-finkelstein-tv-producer-who-uses-the-news-to-find-living-kidney-donors',
    title: 'Five Minutes of Airtime Can Save a Life: How a TV Producer Turned the News Into a Lifeline',
    seo_title: 'How Lauren Finkelstein Uses the News to Find Kidney Donors',
    seo_description:
      'Lauren Finkelstein was a TV producer who asked a simple question: what if the news helped save one person? How Save One Person went from an idea to PIX11, FOX 5 and 1010 WINS.',
    excerpt:
      'Lauren Finkelstein spent years making TV promos. Then she asked what would happen if a station used that same airtime to save one person. Here is how the idea grew, and what it has done.',
    featured_image_url:
      'https://kglvtgohmfulykkspfmj.supabase.co/storage/v1/object/public/site-assets/wp/2025/04/laurenoyw-633x342.jpg',
    image_alt: 'Lauren Finkelstein, founder of Save One Person, smiling',
    author: 'Save One Person',
    category: 'Our Story',
    published_at: '2026-12-15T12:00:00-05:00',
    tags: ['Lauren Finkelstein', 'Save One Alert', 'PIX11', 'FOX 5', '1010 WINS', 'Living kidney donor'],
    share_text: 'A TV producer asked: what if the news helped save one person? Read how Lauren Finkelstein turned airtime into living kidney donors:',
    show_donate: true,
    related: [
      { href: '/media', label: 'Watch and listen: Save One Person in the media' },
      { href: '/media-alerts', label: 'Work in news, radio or podcasts? Get our media alerts' },
      { href: '/about', label: 'Meet Lauren and the Save One Person team' },
      { href: '/blog/strangers-who-said-yes-living-kidney-donors-found-through-the-media', label: 'Strangers who said yes: real living donor stories' },
      { href: '/how-to-share-a-story', label: 'How to share someone’s story (ready-to-copy posts)' },
    ],
    content: `Every TV station has promos: those short, catchy spots that tell you what to watch next. **Lauren Finkelstein** used to make them for a living. She knew how to make people stop, look up and pay attention in just a few seconds.

Then she started to wonder. What if a station used a few of those seconds to help save one person's life?

That question became Save One Person.

## The day everything changed

In August 2001, Lauren was near a suicide bombing in Jerusalem. She was a short distance away, and she walked away from it. She has said the experience shook her to her core and left her wanting to do something meaningful with her life.

She went to her mentor, [Rabbi Simon Jacobson](/about), and asked him what that should be. His answer was practical: use the skills you already have to make the world better.

Lauren's skill was television. So she decided to use it to tell the stories of people who needed a living organ donor, a bone marrow match or another medical miracle. She founded Save One Person in 2002.

## What is a Save One Alert?

The idea is simple. A **Save One Alert** is a short story about one real person who needs help: who they are, what they need, and how to reach out. Lauren sends it to TV and radio stations, newspapers, podcasts and websites, and asks them to share it.

Not everyone believed in it. Lauren has talked about a former boss who asked her who would ever listen. She kept going anyway. Her advice for anything that looks impossible is not to stare up at the whole mountain. Just take the next step, and then the one after that.

## When the news picked up the phone

Stations did listen, and so did the people at home.

- **FOX 5** in New York told the story of [Elaine DeLeon](/media/fox-covers-save-one-alert-for-mommy-in-search-of-kidney-elaine-deleon), a mother of three who needed a living kidney donor. Hundreds of people responded, so many that the hospital had to turn callers away. Elaine eventually found her match.
- **1010 WINS** put [Stuart Zimmer's story](/success-stories/1010-wins-radio-picks-up-save-one-alert-and-stuart-gets-a-kidney) on the radio. A stranger from the Bronx heard it and gave him her kidney.
- **PIX11** told viewers about [Torrey Greene](/media/pix11-saves-a-life-with-save-one-person-florida-teacher-finds-nj-kidne), a middle school art teacher in Boca Raton, Florida, who had been on dialysis for almost seven years. Three possible donors had already backed out.

## Sara was watching at home in New Jersey

Torrey's story shows why Lauren believes in this so strongly.

**Sara Toffoli** had been thinking about donating a kidney for a while. She was watching PIX11 at home while her husband dozed on the couch. Torrey came on the screen, and something clicked. She wrote to the station.

Sara became Torrey's living kidney donor. She lived in New Jersey and he lived in Florida. Without that broadcast, they might never have heard each other's names. You can [hear Sara talk about it in her own words](/success-stories/sara-toffoli-gave-kidney-to-torrey-greene).

## From local news to national podcasts

Over the years, NY1 News, WWOR Radio, eHealth Radio, the National Enquirer and the Tony Robbins Podcast have featured Save One Person too. PIX11 named Lauren an [Unsung Hero](/media/pix-11-unsung-hero-lauren-finkelstein), and 1010 WINS included her among [NYC's Top 50 Heroes](/media/nycs-top-50-heroes-1010-wins-features-lauren-finkelstein).

Lauren now lives in Miami, and the work goes on from there. In an interview with the New York newspaper *Our Town*, she called it ["a labor of love."](/media/saving-lives-from-the-upper-east-side)

## The dream: five minutes a day

Lauren isn't asking for round-the-clock coverage. Her dream is five minutes a day, on every media outlet in the world, to help save one life.

Think about what that could mean. Many people who might be willing to donate a kidney have simply never heard about someone who needs one. A story gives them a face, a name and a first step to take. After that, a transplant center does the testing and makes every medical decision, and a possible donor can change their mind at any point.

If you work in TV, radio, print or podcasting, you can help make that dream real. [Sign up for our media alerts](/media-alerts) and we'll send you stories of real people who need a living donor now.

## You have an audience too

You don't need a TV station to do what Lauren does. You have family, friends, coworkers, a group chat, maybe a congregation or a team.

Today, three-year-old [William Fritts](/help-william) needs a living kidney donor. So does [Jeffrey Sorrell](/urgent-requests/jeffrey-sorrell), who works in a research lab in Boston and goes to dialysis before sunrise three days a week. Pick one story and send it to three people. Our [ready-to-copy posts](/how-to-share-a-story) make it easy.

You never know who is sitting at home, half watching, waiting for something to click.

This article is for general information and is not medical advice. To learn whether you could be a living donor, talk with a transplant center.`,
  },
  {
    id: 'static-2026-12-08-strangers-who-said-yes',
    slug: 'strangers-who-said-yes-living-kidney-donors-found-through-the-media',
    title: 'Strangers Who Said Yes: 6 Real Stories of Living Donors Found Through TV, Radio and the News',
    seo_title: 'Living Kidney Donor Success Stories: Strangers Who Said Yes',
    seo_description:
      'Real success stories: strangers who saw a Save One Alert on PIX11, 1010 WINS or in the news and became living kidney donors. How one story can save a life.',
    excerpt:
      'A woman in Oklahoma. A woman in the Bronx. A mother of five in London. None of them knew the person they saved until a Save One Alert reached them. Here are their stories.',
    featured_image_url:
      'https://kglvtgohmfulykkspfmj.supabase.co/storage/v1/object/public/site-assets/wp/2025/04/handtouchinghand.jpg',
    image_alt: 'Two hands reaching toward each other: a living donor and the stranger they saved',
    author: 'Save One Person',
    category: 'Success Stories',
    published_at: '2026-12-08T12:00:00-05:00',
    tags: ['Success stories', 'Living kidney donor', 'Save One Alert', 'PIX11', '1010 WINS', 'Kidney swap'],
    share_text: 'Strangers who saw one story on TV or the radio and became living kidney donors. Read their stories:',
    show_donate: true,
    related: [
      { href: '/blog/lauren-finkelstein-tv-producer-who-uses-the-news-to-find-living-kidney-donors', label: 'How a TV producer turned the news into a lifeline' },
      { href: '/success-stories', label: 'All success stories' },
      { href: '/become-a-donor', label: 'Join our living kidney donor list' },
      { href: '/blog/how-living-kidney-donation-works', label: 'How living kidney donation works, step by step' },
      { href: '/blog/not-a-match-you-can-still-help-paired-kidney-exchange', label: 'Not a match? How a kidney swap still helps' },
      { href: '/how-to-share-a-story', label: 'How to share someone’s story (ready-to-copy posts)' },
    ],
    content: `People often ask us the same question: does sharing a story on TV or the radio really find a living donor? Would a stranger actually give a kidney to someone they have never met?

The answer is yes. It has happened again and again. Here are six real stories from our [Success Stories](/success-stories) page, where one story reached one person, and that person said yes.

## 1. Tami read a Save One Alert in Oklahoma

**John Schoueten** of New Jersey had been in renal failure for two years. **Tami Brody**, who lived in Oklahoma, read a Save One Alert about him. She contacted him after she met the first basic criteria, went through testing, and was found to be a match.

After a successful surgery at New York Presbyterian, John is alive and healthy, and several years later he works for the United States Army. [Read John and Tami's story](/success-stories/john-gets-his-life-saved-by-tami-after-she-reads-save-one-alert).

## 2. Regina heard about Stuart on 1010 WINS

In 2004, **Stuart Zimmer** was 36 and on dialysis, with dangerously high blood pressure and terrible migraines. His wife sent out an appeal, and it reached Save One Person. Lauren shared it with her media contacts, and Alice Stockton Rossini at 1010 WINS put his story on the air. It brought in hundreds of calls from people asking about donating.

**Regina Grebb** from the Bronx turned out to be the needle in the haystack. She donated her kidney, and both Stuart and Regina did well after the transplant. [Read Stuart and Regina's story](/success-stories/1010-wins-radio-picks-up-save-one-alert-and-stuart-gets-a-kidney).

## 3. A doctor who needed saving

**Dr. Ronald Richman** spent his career as an internist in New York caring for others. Then he needed a kidney himself. PIX11's Howard Thompson featured his Save One Alert on *Help Me Howard*, and a total stranger from Florida gave him a kidney.

Four years after his transplant, Dr. Richman was doing great, grateful for his health, for his wife Karen, and for the chance to watch his children grow into adults. [Read Dr. Richman's story](/success-stories/donor-match-for-dr-ronald-richman-md).

## 4. From Brooklyn to London to Israel

A Save One Alert about **Richard Woontyler**, a Brooklyn father of eight who needed a kidney, was shared by 1010 WINS and Vos Iz Neias. A London mother of five named **Tzivia** saw it and stepped forward. In the end, she matched with someone else: **Hodaya Amran**, a 10-year-old girl in Israel.

The transplant was a success, and both donor and child are doing well. From Brooklyn to London to Israel: one story crossed an ocean. [Read Hodaya and Tzivia's story](/success-stories/save-one-alert-saves-another-child).

## 5. Different faiths, one gift

**Hershey Fellig**, a religious Jewish man from Los Angeles, needed a kidney. **Marisa**, a devout Catholic woman in Alabama, read about him in a Save One Alert and became his living donor. After the match was made, NBC News covered their story. [Read Hershey and Marisa's story](/success-stories/marisa-gives-kidney-to-a-stranger).

## 6. Bonnie started a chain that saved up to eight lives

**Bonnie LaRossa** watched a Save One Alert on PIX11 and decided to donate a kidney. She gave through a kidney swap program, and her one decision set off a chain of transplants. We later learned that her gift helped save up to eight lives. [Watch Bonnie's story](/success-stories/bonnie-larossa-saved-8-lives-kidney-swap).

Want to know how a swap works? Read [Not a Match? You Can Still Help](/blog/not-a-match-you-can-still-help-paired-kidney-exchange).

## What these stories have in common

None of these donors knew the person they helped. They found out because a story was told: on the radio, on TV, in the news, or in an email alert. Then they took one small step. They called, wrote, or asked a transplant center about testing.

Starting that step does not commit anyone to donate. Every donor in these stories went through a full medical evaluation at a transplant center first, and the transplant team made every medical decision. You can read the whole path, step by step, in [How Living Kidney Donation Works](/blog/how-living-kidney-donation-works), and check the most common worries in our [Myth vs Fact](/living-kidney-donation-myths-facts) guide.

## The next success story is waiting to be written

Right now, three-year-old [William Fritts](/help-william) needs a living kidney donor with type O blood. Two-year-old [Mason Burke](/urgent-requests/mason-burke) of Las Vegas needs one too. Their pages explain exactly how to ask their transplant teams about testing. And [many more people](/urgent-requests) are waiting.

You might be the person who can help. Or you might know them. Every donor above was found because someone shared a story, so the most powerful thing you can do today might be to send William's or Mason's story to three people.

At Save One Person, we believe no one should die because their story wasn't told.

This article is for general information and is not medical advice. To learn whether you could be a living donor, talk with a transplant center.`,
  },
  {
    id: 'static-2026-12-01-not-a-match-paired-exchange',
    slug: 'not-a-match-you-can-still-help-paired-kidney-exchange',
    title: 'Not a Match? You Can Still Help Someone Get a Kidney: How Paired Exchange Works',
    seo_title: 'Not a Kidney Match? How Paired Exchange Still Helps',
    seo_description:
      'Tested to donate a kidney but not a match? Through paired kidney exchange (a kidney swap), you can still help your loved one get a transplant. Here is how it works.',
    excerpt:
      'Being “not a match” is not the end of the story. Through a kidney swap, a willing donor who doesn’t match can still help the person they love get a kidney, and sometimes save several lives at once.',
    featured_image_url: 'https://saveoneperson.org/images/miracles-happen.jpg',
    image_alt: 'Two people joined by a glowing heart with wings: one willing donor can start a chain of transplants',
    author: 'Save One Person',
    category: 'Living Donation',
    published_at: '2026-12-01T12:00:00-05:00',
    tags: ['Paired kidney exchange', 'Kidney swap', 'Living kidney donation', 'Not a match', 'Donor chain'],
    share_text: 'Not a match for someone who needs a kidney? You can still help. Here is how a kidney swap works:',
    show_donate: true,
    related: [
      { href: '/blog/strangers-who-said-yes-living-kidney-donors-found-through-the-media', label: 'Strangers who said yes: 6 real living donor stories' },
      { href: '/become-a-donor', label: 'Join our living kidney donor list' },
      { href: '/ready-to-help', label: 'Not a match? Join the Ready to Help list' },
      { href: '/blog/how-living-kidney-donation-works', label: 'How living kidney donation works, step by step' },
      { href: '/living-kidney-donation-myths-facts', label: 'Myth vs Fact: Living Kidney Donation' },
      { href: '/how-to-share-a-story', label: 'How to share someone’s story (ready-to-copy posts)' },
    ],
    content: `Thirteen-year-old [Gavin Durham](/urgent-requests/gavin-durham) of Randleman, North Carolina needs a kidney transplant. His parents and his aunt were tested to donate. None of them was a match.

Families hear those words, "not a match," every day, and it can feel like a door slamming shut. But for many families it isn't the end of the story. It is the moment to ask a transplant center about **paired kidney exchange**.

## What "not a match" means

To donate a kidney directly to someone, your blood type and tissue type have to be compatible with theirs. A loving, healthy, willing donor can still be the wrong match for the person they want to help. That has nothing to do with how much you love them. It is just biology.

For a long time that was where things stopped. Paired exchange changed that.

## How a kidney swap works

Imagine two families:

- **Family A:** Maria needs a kidney. Her brother wants to donate, but he isn't a match for her.
- **Family B:** James needs a kidney. His wife wants to donate, but she isn't a match for him.

Now imagine Maria's brother is a match for James, and James's wife is a match for Maria. Through paired exchange, the two donors simply **swap**. Maria's brother gives to James, James's wife gives to Maria, and both patients get a transplant.

Each donor still gives a kidney, and each person they love still gets one. It just comes from someone else.

## Chains: when one gift saves several lives

Sometimes a chain begins with a person who wants to donate to anyone who needs a kidney. Their kidney goes to a patient whose own willing donor wasn't a match. That donor then gives to the next patient, whose donor gives to the next, and so on. One act of kindness can turn into several transplants.

That's exactly what happened when **Bonnie LaRossa** saw a Save One Alert on PIX11. She chose to donate a kidney through a swap program, and we later learned that her act of heroism helped save [up to eight lives](/success-stories/bonnie-watches-save-one-alert-on-pix11-and-enters-kidney-swap-program-8-lives-saved).

Bonnie didn't know any of those people when she turned on the TV. One story reached one person, and that person started a chain.

## Who can take part

Paired exchange runs through transplant centers. Many centers in the U.S. take part, often through national programs that search for matches across many hospitals. Every center has its own rules, so the first step is always the same: **talk to the patient's transplant center** and ask whether paired exchange is an option.

Just like any living donor, a donor in a swap goes through a full medical evaluation first, and can stop at any time. In most cases the donor's medical costs are covered by the recipient's insurance. The transplant center's financial coordinator can explain exactly what is covered. You can read the whole process, step by step, in [How Living Kidney Donation Works](/blog/how-living-kidney-donation-works).

Remember: buying or selling organs is illegal. A kidney swap is a gift for a gift, never a payment.

## Questions to ask a transplant center

If you or someone you love was told "not a match," write these down for the next call:

- Do you take part in paired kidney exchange?
- Can I enter a swap on behalf of the person I want to help?
- How long does a search for a swap usually take at your center?
- What does the donor evaluation involve, and who pays for it?

## If you're not a match for anyone you know

You can still help. Some people who were tested for a friend, a neighbor or a stranger on TV aren't a match, but are still ready to give. Join our [Ready to Help list](/ready-to-help) and we'll reach out when the next patient needs a living donor. Or join our [living kidney donor list](/become-a-donor). Signing up never commits you.

## Who is waiting right now

Three-year-old [William Fritts](/help-william) needs a living kidney donor with type O blood. [Gavin Durham](/urgent-requests/gavin-durham), 13, needs a living kidney donor who is 18 or older with blood type B or O; his transplant team is at Duke Health, and his page links to Duke's free, confidential screening form.

Even if you aren't their match, your willingness matters. And sharing their stories could reach the person who is.

At Save One Person, we believe no one should die because their story wasn't told.

This article is for general information and is not medical advice. Every transplant center has its own rules, so always talk with a transplant center about your situation.`,
  },
  {
    id: 'static-2026-11-25-how-to-pray-for-a-miracle',
    slug: 'how-to-pray-for-a-miracle',
    title: 'How to Pray for a Miracle: 5 Simple Steps From Someone Who Has Seen Them Happen',
    seo_title: 'How to Pray for a Miracle: 5 Simple Steps',
    seo_description:
      'Need a miracle? Here is a simple, practical way to pray for one, from Lauren Finkelstein, founder of Save One Person, who has watched strangers become living kidney donors.',
    excerpt:
      'You don’t need special words or a special place to pray for a miracle. Here are five simple steps, and the true story of a prayer that found a living kidney donor.',
    featured_image_url: 'https://saveoneperson.org/images/miracles-light.jpg',
    image_alt: 'Warm light shining through, a symbol of hope and miracles',
    author: 'Lauren Finkelstein',
    category: 'Miracles',
    published_at: '2026-11-24T21:00:00-05:00',
    tags: ['Prayer', 'Miracles', 'Faith', 'Hope', 'How to Create a Miracle'],
    share_text: 'Need a miracle? This simple way to pray for one might help someone you love:',
    show_donate: true,
    related: [
      { href: '/success-stories', label: 'Real miracles from Save One Person' },
      { href: '/urgent-requests', label: 'People who need a miracle right now' },
    ],
    content: `Most of us start praying for a miracle the same way: late at night, scared, asking for everything at once. That's human. But over years of helping people find living kidney donors through the media, I've noticed that the people who receive miracles often pray in a particular way: clearly, honestly, and with their sleeves rolled up.

Here is a simple way to pray for a miracle, whatever your faith or tradition.

## 1. Say exactly what you need

A miracle starts with a clear request. Instead of "please let things get better," finish this sentence: **"Please help me with..."** Keep rewriting it until it's one specific sentence. When you name what you need, you stop drifting and start moving toward it.

## 2. Speak honestly, the way you'd talk to someone who loves you

You don't need special words or a special place. Speak to G-d, to the universe, or to whatever you feel is bigger than you. Say what scares you. Say what you want. Prayer isn't a performance; it's a conversation.

## 3. Add a promise: "And I will do my part by..."

Heshy Fellig needed a living kidney donor and couldn't find one. He flew to the Holy Land to pray at the graves of righteous souls. Then he kept doing his part. Soon after, a Save One Person alert about him ran in an email called Joke of the Day, and a Catholic woman from Alabama who had never met a Jew became his living kidney donor.

Prayer and action aren't opposites. They are two hands clapping. Write down one thing you will do this week, then do it.

## 4. Hand over what you can't control

Part of prayer is letting go. You give the part you can't control to something bigger, so you can put your full energy into the part you can. Many people describe a calm that arrives before anything outside them changes. That calm is the ground you stand on while you wait.

## 5. Pray for someone else's miracle too

The surest way to find a miracle is to be one for someone else. Pick one person who is struggling and pray for them by name. Tell them you're praying for them. Better yet, ask what they need.

## A simple practice for the next 12 days

- Sit quietly for three minutes with a hand on your heart.
- Say your one-sentence request out loud.
- Add: "And I will do my part by..."
- Do one small action before bed.

## If you know someone who needs a miracle

Save One Person shares the stories of people who need a living organ donor or a medical miracle, so the person who can save them finds out. [Read this week's urgent requests](/urgent-requests) and share one story with three people. That's a prayer with legs.`,
  },
  {
    id: 'static-2026-11-25-how-to-keep-hope',
    slug: 'how-to-keep-hope-when-someone-you-love-is-sick',
    title: 'How to Keep Hope When Someone You Love Is Sick',
    seo_title: 'How to Keep Hope When Someone You Love Is Sick',
    seo_description:
      'When someone you love is seriously ill, hope can feel impossible. Here are gentle, practical ways to hold on to hope, from the founder of Save One Person.',
    excerpt:
      'When someone you love is seriously ill, hope can feel foolish. It isn’t. Here are practical ways to hold on to it, and why sometimes hope is the most realistic thing you have.',
    featured_image_url: 'https://saveoneperson.org/images/og-miracles.jpg',
    image_alt: 'Save One Person: miracles happen when one story is shared',
    author: 'Lauren Finkelstein',
    category: 'Miracles',
    published_at: '2026-11-24T21:00:00-05:00',
    tags: ['Hope', 'Caregivers', 'Faith', 'Miracles', 'Living donors'],
    share_text: 'For anyone with a loved one who is sick right now, this is worth reading:',
    show_donate: true,
    related: [
      { href: '/urgent-requests/submit', label: 'Does your loved one need a living donor? Tell us their story' },
      { href: '/blog/how-to-find-a-living-kidney-donor', label: 'How to find a living kidney donor' },
    ],
    content: `When someone you love is seriously ill, the days get long and the news can be hard. People may tell you to "be realistic." Some may even tell you to stop hoping.

A doctor once told me that families of patients in a coma should stop hoping and let go. A week later, the woman translating a class for me hugged her seven-year-old son and said, "He was in a coma for several months, and now he's back with me. He's my miracle child." I've never forgotten it.

Hope isn't the same as denial. You can listen carefully to the doctors, make hard decisions, and still hold on to hope. Here are some ways that help.

## Feed your hope on purpose

Fear and hope are both stories about a future that hasn't happened yet. Since you're telling yourself a story either way, choose one that gives you strength. Collect true stories of people who recovered or received a miracle, and read them when doubt creeps in. Limit the scary late-night searching.

## Do one thing, then the next thing

Looking at the whole mountain is overwhelming. Look at the next step instead: one phone call, one question for the medical team, one person to ask for help. Small actions turn helpless waiting into hopeful doing.

## Use your voice

Ask the extra question. Ask for a second opinion if you want one. If your loved one needs a living kidney donor, tell their story. Many living donors are found because someone was willing to share. Save One Person can help: [tell us their story](/urgent-requests/submit).

## Let yourself have a moment of joy

It can feel wrong to laugh when someone you love is sick. But joy refuels you so you can keep going. One song, one funny show, one walk outside. You're allowed.

## Don't do it alone

Ask friends to take on specific jobs: meals, rides, sharing a story online, sitting with you in the waiting room. People want to help; they're waiting to be asked.

## Notice the miracles you already have

Even in the hardest seasons, there are small miracles: a kind nurse, a good day, a stranger who offers to help. Write three down each night. Gratitude doesn't replace hope; it keeps you steady while you hope.

*If you or someone you love is struggling emotionally, please reach out to a doctor, counselor or someone you trust. You don't have to carry this alone.*`,
  },
  {
    id: 'static-2026-11-24-how-living-donation-works',
    slug: 'how-living-kidney-donation-works',
    title: 'How Living Kidney Donation Works: From the First Phone Call to Recovery',
    seo_title: 'How Living Kidney Donation Works: Steps, Surgery, Recovery',
    seo_description:
      'Thinking about donating a kidney? Here is how living kidney donation works, step by step: the first call, the donor evaluation, surgery, recovery, costs and follow-up.',
    excerpt:
      'What actually happens when you offer to donate a kidney? A plain-language walk through every step, from your first call to a transplant center to life after donation.',
    featured_image_url: 'https://saveoneperson.org/images/miracles-happen.jpg',
    image_alt: 'Two people joined by a glowing heart with wings: one story shared, one living donor found, one life saved',
    author: 'Save One Person',
    category: 'Living Donation',
    published_at: '2026-11-24T12:00:00-05:00',
    tags: ['Living kidney donation', 'Kidney donor evaluation', 'Donor surgery', 'Donor recovery', 'Paired exchange'],
    share_text: 'Ever wondered how living kidney donation actually works? This simple step-by-step guide explains it:',
    show_donate: true,
    related: [
      { href: '/blog/strangers-who-said-yes-living-kidney-donors-found-through-the-media', label: 'Strangers who said yes: 6 real living donor stories' },
      { href: '/become-a-donor', label: 'Join our living kidney donor list' },
      { href: '/living-kidney-donation-myths-facts', label: 'Myth vs Fact: Living Kidney Donation' },
      { href: '/blog/how-to-find-a-living-kidney-donor', label: 'How to find a living kidney donor' },
      { href: '/help-william', label: 'Could you be 3-year-old William’s donor?' },
      { href: '/faq', label: 'Living donor FAQ' },
    ],
    content: `This Thanksgiving, many of us will sit around a table and give thanks for the people we love. For thousands of families, there is one more thing they are hoping for: a kidney. More than 94,000 people in the United States are waiting for a kidney transplant, and a **living donor** is often their fastest path to one.

Most people have never been asked to think about living donation, so it can feel mysterious or scary. Here is what really happens, step by step, in plain language.

## Step 1: The first call (no commitment)

It starts with a phone call or an online form. You contact the **transplant center** where the patient is listed (or, if you want to give to anyone who needs it, a transplant center near you). Usually you answer a confidential health history questionnaire first.

Making that first call does **not** commit you to anything. As NewYork-Presbyterian puts it, going through the evaluation "doesn't mean potential donors are committing to donate." You can stop at any point.

## Step 2: The donor evaluation

If the questionnaire looks good, the center invites you for a full evaluation. According to the [National Kidney Foundation](https://www.kidney.org/kidney-topics/living-kidney-donor-evaluation), most living donor evaluations take about two days. It usually includes:

- **Blood and urine tests** to check your kidney function, blood type and overall health
- **Imaging**, such as a CT scan, so the surgeons can see your kidneys
- **Heart and lung checks**, such as an EKG and a chest X-ray
- **Meetings with the team**: a nurse coordinator, a kidney doctor, a surgeon, a social worker and a financial coordinator

You will also meet an **Independent Living Donor Advocate**. This person is on **your** side, not the patient's. Their job is to make sure your rights as a donor are protected and that your decision is truly yours.

Then a selection committee reviews everything and decides whether donating is safe for you. That decision protects you first.

## Step 3: Not a match? You can still help

Many willing donors learn they are not a match for the person they wanted to help. That is not the end of the story. Through **paired kidney exchange**, you donate to a stranger who matches you, and a donor who matches your loved one gives to them. These swaps can form chains that save several lives.

When Bonnie LaRossa saw a Save One Alert on PIX11, she entered a kidney swap program, and [8 lives were saved](/success-stories/bonnie-watches-save-one-alert-on-pix11-and-enters-kidney-swap-program-8-lives-saved). Read more in [Not a Match? You Can Still Help](/blog/not-a-match-you-can-still-help-paired-kidney-exchange).

## Step 4: The surgery

Almost every living kidney donor today has a **laparoscopic nephrectomy**, a surgery done through small incisions. [University of Utah Health](https://healthcare.utah.edu/transplant/living-donor/kidney/surgery) says the operation usually lasts three to five hours, and most donors stay in the hospital for one to three days.

## Step 5: Recovery

Recovery is different for everyone, and your own surgeon will give you instructions. University of Utah Health tells donors to take it easy for two to three weeks after they go home, and says full recovery usually takes up to four weeks. Most people live full, healthy lives with one kidney.

## Step 6: Follow-up care

Transplant centers check on donors after surgery, typically with visits at about six months, one year and two years. After that, you keep seeing your own doctor every year, like anyone else.

## What about the cost?

Donors often worry about money. In most cases the **recipient's insurance** pays for the donor's evaluation, surgery and hospital stay. The [National Living Donor Assistance Center](https://livingdonorassistance.org/How-to-Apply/How-NLDAC-Helps) can help eligible donors with travel, lost wages and dependent care. Ask the center's financial coordinator what applies to you.

Remember: buying or selling organs is illegal. Living donation is always a gift.

## Who is waiting right now

Three-year-old [William Fritts](/help-william) does 10 hours of dialysis every night and needs a living kidney donor with type O blood. [Karen Zabriskie](/urgent-requests/karen-zabriskie), 56, has lived with polycystic kidney disease since she was 17 and is also hoping for a living donor. You can read their stories and many more on our [Urgent Requests](/urgent-requests) page.

## A conversation worth having at the table

You don't have to decide anything today. But this Thanksgiving, you could talk about it. Ask your family if they've ever thought about living donation. Share this article. One conversation, one share, could reach the person who becomes someone's miracle.

At Save One Person, we believe no one should die because their story wasn't told.

This article is for general information and is not medical advice. Every transplant center has its own rules, so always talk with a transplant center about your situation.`,
  },
  {
    id: 'static-2026-11-23-find-living-kidney-donor',
    slug: 'how-to-find-a-living-kidney-donor',
    title: 'How to Find a Living Kidney Donor: A Step-by-Step Guide for Patients and Families',
    seo_title: 'How to Find a Living Kidney Donor (Step-by-Step Guide)',
    seo_description:
      'Practical steps to find a living kidney donor: talk to your transplant center, choose a donor champion, share your story safely, use paired exchange, and know what donors pay (usually nothing).',
    excerpt:
      'Asking someone for a kidney is the hardest ask there is. These are the steps that work, from your transplant center to your story going public, plus what living donors need to know.',
    featured_image_url: 'https://saveoneperson.org/images/miracles-light.jpg',
    image_alt: 'A heart surrounded by a phone, newspaper, TV and microphone: sharing a story to find a living donor',
    author: 'Save One Person',
    category: 'Living Donation',
    published_at: '2026-11-23T12:00:00-05:00',
    tags: ['Living kidney donor', 'How to find a donor', 'Donor champion', 'Paired exchange', 'Kidney transplant'],
    share_text: 'Need a living kidney donor, or know someone who does? This step-by-step guide can help:',
    show_donate: true,
    related: [
      { href: 'https://save-one-person-inc.kit.com/5c129162dc', label: 'Get the free guide: How to Find a Living Kidney Donor' },
      { href: '/ready-to-help', label: 'Join the Ready to Help list' },
      { href: '/urgent-requests/submit', label: 'Ask Save One Person to share your story' },
      { href: '/living-kidney-donation-myths-facts', label: 'Myth vs Fact: Living Kidney Donation' },
      { href: '/become-a-donor', label: 'Become a living kidney donor' },
      { href: '/blog/how-living-kidney-donation-works', label: 'How living kidney donation works, step by step' },
      { href: '/success-stories', label: 'Success stories' },
    ],
    content: `More than 94,000 people in the United States are waiting for a kidney transplant ([HRSA/OPTN data, January 2026](https://hrsa.unos.org/data)). Many will wait years for a kidney from a deceased donor. A **living donor** can change that: a healthy person gives one of their two kidneys, and the patient can get a transplant much sooner. In 2025, [7,237 people became living organ donors](https://unos.org/?p=321603) in the U.S.

But the hardest part is often the ask itself. Some patients say finding a donor is harder than the transplant. Here are the steps that work.

**Free guide:** want these steps in one simple guide you can keep? [Get our free guide, How to Find a Living Kidney Donor](https://save-one-person-inc.kit.com/5c129162dc), sent to your email.

## 1. Start with your transplant center

Before you ask anyone, get evaluated and listed at a transplant center, and ask to meet its **living donor coordinator**. They will tell you:

- What a donor for you would need (for example, blood type and health requirements)
- How potential donors contact the center confidentially
- The center's policy on donors who find you through social media or the news

All testing, matching and medical decisions are made by the transplant center, never by the patient or by Save One Person. That protects both you and your donor.

## 2. Choose a donor champion

Many people never ask a single person, because it feels impossible to ask for yourself. A **donor champion** is a family member or friend who asks for you. They learn the basics of living donation, share your story, answer simple questions, and point people to your transplant center. It is often easier for a champion to say "my friend needs a kidney" than for you to say "I need yours."

## 3. Tell your story, and make it easy to act on

People respond to people, not statistics. A good story includes:

- **Who you are**: your name, a photo, your family, what you love
- **What you need**: a living kidney donor, and your blood type if your center says it helps
- **How to help**: the transplant center's living donor phone number or email. Share the center's contact, not your personal phone number.
- **A link** people can share

Then share it everywhere you belong: Facebook, Instagram, WhatsApp groups, your church or synagogue bulletin, your workplace newsletter, your kids' school, your alumni group. Every share reaches a new circle.

**Be careful:** buying or selling organs is illegal. If anyone offers you a kidney for money, don't engage, and tell your transplant center.

## 4. Take your story to the media

TV, radio and newspapers reach people your social circle never will. When FOX 5 aired our Save One Alert for Elaine DeLeon, a mom in a desperate search for a living kidney donor, hundreds of people called in wanting to help her, so many that the hospital had to turn people away. When a living donor need is shared in the right place, people are ready and willing to help.

Local stations and newspapers look for human stories with a clear way to help. Save One Person was created to do exactly this: [tell us your story](/urgent-requests/submit) and we'll help share it.

## 5. Remember paired exchange

Many willing donors find out they aren't a match. That doesn't have to end it. Through **paired kidney exchange**, your donor gives a kidney to another patient who matches them, and in return you receive a kidney from a donor who matches you. Exchanges can create chains that save several lives. Ask your transplant center about it early.

## 6. What donors should know about cost

Donors often worry they can't afford it. In most cases:

- The **recipient's insurance** covers the donor's medical costs for evaluation and surgery.
- The federal [National Living Donor Assistance Center](https://livingdonorassistance.org/How-to-Apply/How-NLDAC-Helps) can help eligible donors with travel, lost wages and dependent care, up to $6,000.
- Donors who give through the National Kidney Registry's [Donor Shield](https://www.kidneyregistry.org/for-donors/kidney-donation-blog/donor-shield-and-nldac-who-offers-the-most-support-and-protections-for-kidney-donors/) program can get additional lost-wage reimbursement and protections.

Your transplant center's financial counselor can explain exactly what applies.

## Not a match? You can still save a life

If you stepped forward for someone and weren't the match, your kindness still matters. Join Save One Person's [Ready to Help list](/ready-to-help), and we'll reach out when the next patient needs a living donor. Joining never commits you to donate.

At Save One Person, we believe no one should die because their story wasn't told.

This article is for general information and is not medical advice. Always talk with a transplant center about your situation.`,
  },
  {
    id: 'static-2026-11-17-william',
    slug: 'william-fritts-3-year-old-needs-a-living-kidney-donor',
    title: 'William Is 3 Years Old and Needs a Living Kidney Donor',
    seo_title: '3-Year-Old William Fritts Needs a Living Kidney Donor (Type O)',
    seo_description:
      'William, almost 3, has end-stage kidney disease and does 10 hours of dialysis every night. Learn who could be his living kidney donor and how sharing helps.',
    excerpt:
      'William loves Bluey, bubbles and trips to the park. He also does 10 hours of dialysis every night. His family says a living donor may be his best chance.',
    featured_image_url: 'https://kglvtgohmfulykkspfmj.supabase.co/storage/v1/object/public/site-assets/william-banner.jpg',
    image_alt: 'William Fritts, age 3, who needs a living kidney donor',
    author: 'Save One Person',
    category: 'Urgent Request',
    published_at: '2026-11-17T12:00:00-05:00',
    tags: ['William Fritts', 'Living kidney donor', 'Pediatric kidney transplant', 'Type O donor', 'Paired exchange'],
    share_url: 'https://saveoneperson.org/help-william',
    share_text: '3-year-old William needs a living kidney donor. Could it be you? Please share:',
    show_donate: false,
    related: [
      { href: '/help-william', label: 'Help William find his donor' },
      { href: '/urgent-requests/help-william-find-a-living-kidney-donor', label: 'William’s full story' },
      { href: '/living-kidney-donation-myths-facts', label: 'Myth vs Fact: Living Kidney Donation' },
      { href: '/become-a-donor', label: 'Join our living kidney donor list' },
      { href: '/success-stories', label: 'Success stories' },
    ],
    content: `William Fritts loves Mickey Mouse and Bluey. He loves stickers, bubbles and trips to the park. He loves reading, eating fries, being outside, and playing with his brothers, his baby sister and the family dog. He is almost 3 years old.

He also has end-stage kidney disease, and he needs a living kidney donor.

## A tiny fighter from day one

William was born at 30 weeks, weighing just 3 pounds, 13 ounces. He arrived alongside his twin brother, Beau. When William was only 3 days old, doctors diagnosed him with a posterior urethral valve (PUV) obstruction. It led to end-stage kidney disease.

Since then, his family has built their days and nights around keeping him well.

## What an ordinary day looks like for William

- **10 hours of dialysis every night.** William receives continuous cycling peritoneal dialysis at home while he sleeps.
- **A G-tube** that helps with his nutrition.
- **10 medications every day.**
- **Three specialists** and many appointments each month.

Through all of it, he is still a little boy who would rather be at the park blowing bubbles.

## Why a living donor matters so much

William has been on the deceased donor waiting list since October 17, 2025. His family was recently told that finding a living donor may be their best chance of getting him the kidney he needs.

A living donor is a healthy person who gives one of their two kidneys while they are alive. Most people can live a full, healthy life with one kidney. The patient's transplant center does all of the testing and makes every medical decision, usually at no cost to the donor, and a potential donor can stop at any time. If you have medical questions, the transplant team is the right place to ask them.

## Could you be William's match?

William's family is looking for a healthy potential donor who has:

- **Type O blood**
- **An age under 55**
- **A BMI below 30**

If that sounds like you, you can ask about match testing by emailing William's living donor team at [kidneylivingdonor@kumc.edu](mailto:kidneylivingdonor@kumc.edu). Asking questions does not commit you to anything.

## You don't have to be a match to help

Not type O? Don't rule yourself out. Through **paired kidney exchange**, a donor who isn't a match for William can still help him get a kidney. You give a kidney to a patient who matches you, and in return a donor who matches William gives to him. Ask the transplant team about paired exchange when you reach out.

Paired exchange can create a chain of transplants. When Bonnie LaRossa saw a Save One Alert on PIX11, she entered a kidney swap program, and [8 lives were saved](/success-stories/bonnie-watches-save-one-alert-on-pix11-and-enters-kidney-swap-program-8-lives-saved). Here is [how a kidney swap works](/blog/not-a-match-you-can-still-help-paired-kidney-exchange).

## A share can be the miracle

Many of our success stories started the same way: someone saw a story on TV, on the radio or online, and reached out. Sara watched TV, [saw a man who needed to be saved, and saved a life](/success-stories/sara-watches-tv-sees-a-man-who-needs-to-be-saved-and-saves-a-life). Tami [read a Save One Alert and saved John's life](/success-stories/john-gets-his-life-saved-by-tami-after-she-reads-save-one-alert).

William's donor might not be you. But it might be your neighbor, your coworker, your cousin, or someone in your church or synagogue. They will only find out about William if someone tells them. Nickelodeon and SNL star Madisyn Shipman is helping share his story. You can watch her message on [William's page](/help-william).

## Easy ways to share William's story

- Post **saveonepersonnow.org/help-william** on Facebook, Instagram, X or WhatsApp.
- Text it to friends and family, especially anyone who knows they have type O blood.
- Ask your church, synagogue, school or workplace to include William in their newsletter.
- Ask your local TV station, radio station or newspaper to cover his story.

At Save One Person, we believe no one should die because their story wasn't told. Please help tell William's.`,
  },
]

export function getStaticBlogPost(slug: string) {
  return STATIC_BLOG_POSTS.find((p) => p.slug === slug)
}
