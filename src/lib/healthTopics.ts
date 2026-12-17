// Health topic pages at /health/[slug] — built for the Google Ad Grant (health words had the
// best click-through rates in Save One Person's past campaigns). Each page: Lauren's Health Hack
// videos + simple tips + a Save One Person Alert patient box + Save One Alert signup + donate.
// Video ids come from src/lib/healthHacks.ts.

export type HealthTopic = {
  slug: string
  label: string
  title: string // <h1> and page title
  seoTitle: string
  description: string
  intro: string
  videos: string[] // Health Hack YouTube ids
  tips: { title: string; text: string }[]
  helpLine: string // bridge from the topic to helping someone who needs a living kidney donor
}

export const HEALTH_TOPICS: HealthTopic[] = [
  {
    slug: 'are-peptides-safe',
    label: 'Peptides',
    title: 'Are Peptides Safe? 3 Things to Be Aware Of',
    seoTitle: 'Are Peptides Safe? 3 Things to Be Aware Of',
    description:
      'Peptide shots and pills are everywhere online. Before you try one, here are 3 things to be aware of: little human research, unknown side effects, and they are lab-made.',
    intro:
      'Peptide shots and pills are all over social media. Before you try one, Carolyn Marin, director of the Ann Wigmore Institute (annwigmore.org), shares three things to be aware of.',
    videos: ['peptide-buzzkill'],
    tips: [
      { title: 'Little human research', text: 'For many popular peptides sold online, like BPC-157, most of the studies were done on animals, not people.' },
      { title: 'Unknown side effects', text: 'Nobody knows the long-term risks yet. Injecting anything also carries a risk of reactions and infection.' },
      { title: 'Not from Mother Earth', text: 'They are made in a lab. Many are sold online "for research use only," so you cannot be sure what is really in the vial.' },
      { title: 'Most are not FDA-approved', text: 'A few peptide medicines, like insulin, are approved. Many of the trendy ones are not approved for people.' },
      { title: 'Ask your doctor first', text: 'Before you take any peptide, talk with your doctor about the risks and what is right for you.' },
      { title: 'Try food first', text: 'Real, living foods like sprouts, greens and fresh juices give your body what it needs, straight from nature.' },
    ],
    helpLine: 'Your body is a gift. So is a kidney. Someone is waiting for a living kidney donor right now. Read their story and share it. It takes one minute, and it could save a life.',
  },
  {
    slug: 'how-to-reduce-stress',
    label: 'Stress',
    title: 'How to Avoid Stress: 7 Simple Ways to Calm Down Today',
    seoTitle: 'How to Avoid Stress: 7 Simple Ways to Calm Down Today',
    description:
      'Simple, free ways to avoid and reduce stress: slow breathing, time outside, sleep, less caffeine and alcohol, and helping someone else. Short videos from Lauren Finkelstein.',
    intro:
      'Stress is called the silent killer for a reason. It builds up quietly, in your body and your mind. The good news: some of the best ways to calm down are free, and you can start in the next five minutes.',
    videos: ['qNfAex-Iwus', 'lAz7Zu5xpuk', 'mQ8sgIYbJuc'],
    tips: [
      { title: 'Breathe slowly', text: 'Breathe in through your nose for a count of four, then breathe out even slower. A few slow breaths tell your body it is safe.' },
      { title: 'Get outside', text: 'A short walk, your backyard, a sunrise. Time in nature is one of the quickest ways to quiet your mind.' },
      { title: 'Move your body', text: 'Walking, stretching or dancing every day helps your body burn off stress.' },
      { title: 'Protect your sleep', text: 'Go to bed and wake up at about the same time. A tired body feels stress more.' },
      { title: 'Cut back on caffeine and alcohol', text: 'Both can make you more jittery and anxious, and alcohol can make sleep worse.' },
      { title: 'Change your thoughts', text: 'Notice what you tell yourself. Gratitude and a kinder inner voice can change how your body feels.' },
      { title: 'Help someone else', text: 'Doing something kind for another person takes you out of your own worries. It is one of the best stress relievers there is.' },
    ],
    helpLine: 'Want to feel better right now? Help someone. Read about a person who needs a living kidney donor and share their story. It takes one minute, and it could save a life.',
  },
  {
    slug: 'heart-healthy-foods',
    label: 'Heart Health',
    title: 'Heart Healthy Foods: What to Eat for a Stronger Heart',
    seoTitle: 'Heart Healthy Foods: What to Eat for a Stronger Heart',
    description:
      'Easy heart healthy foods to add to your plate: greens, beans, berries, nuts and seeds, whole grains and olive oil. Short videos from Lauren Finkelstein.',
    intro:
      'What you eat every day can help protect your heart. You do not need a perfect diet. Start by adding more real, plant-rich foods to the plate you already eat.',
    videos: ['Y4F9fmR6sXk', 'NCn-DD6Ui98', 'tVcxVnwFh2M'],
    tips: [
      { title: 'Leafy greens', text: 'Spinach, kale and other greens are full of vitamins, minerals and fiber.' },
      { title: 'Beans and lentils', text: 'Filling, full of fiber and protein, and cheap.' },
      { title: 'Berries', text: 'Blueberries, strawberries and other berries are a sweet way to add color and fiber.' },
      { title: 'Nuts and seeds', text: 'A small handful of walnuts, almonds, flax or chia seeds gives you healthy fats.' },
      { title: 'Whole grains', text: 'Oats, brown rice and other whole grains instead of white bread and sugar.' },
      { title: 'Olive oil', text: 'Use it in place of butter and other solid fats.' },
      { title: 'Less salt and processed food', text: 'Most salt comes from packaged and restaurant food, not the salt shaker.' },
    ],
    helpLine: 'Your heart is for loving, too. Right now, someone is waiting for a living kidney donor. Read their story and share it. You could be the one who reaches the person who saves them.',
  },
  {
    slug: 'how-much-water-should-i-drink-a-day',
    label: 'Water',
    title: 'How Much Water Should I Drink a Day?',
    seoTitle: 'How Much Water Should I Drink a Day? Simple Answer',
    description:
      'How much water do you need each day? A simple guide to daily water, signs you need more, and easy ways to drink more. Short video from Lauren Finkelstein.',
    intro:
      'Water helps every part of your body work, including your kidneys, which filter your blood every day. Here is a simple guide to how much you need.',
    videos: ['0Ism8fM1kC0', 'Y4F9fmR6sXk', 'lAz7Zu5xpuk'],
    tips: [
      { title: 'A simple daily guide', text: 'U.S. health experts say adult women need about 11.5 cups (2.7 liters) of fluid a day and men about 15.5 cups (3.7 liters), from all drinks and foods together.' },
      { title: 'Check your color', text: 'Pale yellow urine usually means you are drinking enough. Dark yellow means drink more.' },
      { title: 'Drink more when you sweat', text: 'Heat, exercise and illness all mean your body needs extra water.' },
      { title: 'Start your morning with a glass', text: 'Drink a glass of water before coffee or breakfast.' },
      { title: 'Keep a bottle with you', text: 'If it is in your hand, you will drink it.' },
      { title: 'Eat your water', text: 'Cucumbers, watermelon, oranges and soups count, too.' },
    ],
    helpLine: 'Your kidneys work hard for you every day. Thousands of people are waiting for a kidney right now. One of them could be helped by someone like you. Read their story and share it.',
  },
]

export function getHealthTopic(slug: string) {
  return HEALTH_TOPICS.find((t) => t.slug === slug)
}
