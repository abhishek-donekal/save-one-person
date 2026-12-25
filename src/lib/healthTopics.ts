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
      { title: 'Little human research', text: 'For many popular peptides sold online, most of the studies were done on animals, not people.' },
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
    seoTitle: 'Heart Healthy Foods List: What to Eat for a Stronger Heart',
    description:
      'Heart healthy foods to add to your plate, with tips from nutritionist Dr. Lisa Young, PhD, RDN: oatmeal, chickpeas, tomatoes, almonds, cauliflower, olive oil, and easy everyday swaps.',
    intro:
      'What you eat every day can help protect your heart. Our friend Dr. Lisa Young, PhD, RDN, an internationally known nutritionist and author of The Portion Teller Plan, shares her favorite heart healthy foods and easy swaps. Read more from her at drlisayoung.com.',
    videos: ['Y4F9fmR6sXk', 'NCn-DD6Ui98', 'tVcxVnwFh2M'],
    tips: [
      { title: 'Oatmeal', text: 'Its soluble fiber may help lower cholesterol and keep blood sugar steady. Dr. Young tops it with fruit instead of sugar.' },
      { title: 'Chickpeas and beans', text: 'Protein, fiber, folate and iron in one cheap, filling food. Roasted chickpeas make a great crunchy salad topper.' },
      { title: 'Tomatoes', text: 'Full of lycopene, vitamin C, potassium and fiber. If you buy tomato sauce, check the label for added sugar and salt.' },
      { title: 'Almonds and other nuts', text: 'Healthy fats, vitamin E and magnesium. Dr. Young\u2019s portion tip: about one ounce, roughly 23 almonds.' },
      { title: 'Cauliflower and leafy greens', text: 'Fiber, vitamins C and K, folate and potassium, and very low in calories. Try spinach on a veggie burger.' },
      { title: 'Olive oil instead of butter', text: 'Rich in good fats and antioxidants. One to two tablespoons on a salad is plenty.' },
      { title: 'Fatty fish, if you eat fish', text: 'Salmon and sardines have omega-3 fats. The American Heart Association suggests fish twice a week.' },
      { title: 'Smart swaps', text: 'Nuts instead of chips. A bean burger instead of a hamburger. A colorful salad instead of fried sides. Small changes add up.' },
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
      { title: 'Is the "half your weight" rule true?', text: 'It is a popular shortcut: a 160-pound person would drink 80 ounces, or 10 cups. Experts do not set one number for everyone, because you also get water from food and other drinks. If you have kidney or heart disease, ask your doctor how much is right for you.' },
      { title: 'Check your color', text: 'Pale yellow urine usually means you are drinking enough. Dark yellow means drink more.' },
      { title: 'Drink more when you sweat', text: 'Heat, exercise and illness all mean your body needs extra water.' },
      { title: 'Start your morning with a glass', text: 'Drink a glass of water before coffee or breakfast.' },
      { title: 'Keep a bottle with you', text: 'If it is in your hand, you will drink it.' },
      { title: 'Eat your water', text: 'Cucumbers, watermelon, oranges and soups count, too.' },
    ],
    helpLine: 'Your kidneys work hard for you every day. Thousands of people are waiting for a kidney right now. One of them could be helped by someone like you. Read their story and share it.',
  },
  {
    slug: 'how-to-live-longer-naturally',
    label: 'Live Longer',
    title: 'How to Live Longer Naturally: 7 Simple Habits',
    seoTitle: 'How to Live Longer Naturally: 7 Simple Habits',
    description:
      'Simple, natural habits linked to a longer, healthier life: plant-rich food, daily movement, sleep, less stress, purpose and people you love. Short videos from Lauren Finkelstein.',
    intro:
      'You do not need a miracle pill to live a longer, healthier life. The habits that matter most are simple, free and natural, and you can start one today.',
    videos: ['yXMI88Gj--8', 'VVXYFd3R3XE', 'W2s7o-yfjAw'],
    tips: [
      { title: 'Eat mostly plants', text: 'Fill your plate with vegetables, greens, beans, fruit, nuts and whole grains.' },
      { title: 'Move every day', text: 'Walking, stretching, dancing or bouncing on a rebounder. Daily movement matters more than hard workouts.' },
      { title: 'Sleep well', text: 'Aim for 7 to 9 hours, and go to bed at about the same time each night.' },
      { title: 'Calm your stress', text: 'Slow breathing, time outside and quiet moments help your body reset.' },
      { title: 'Stay close to people', text: 'Friends, family and community are linked to longer lives.' },
      { title: 'Live with purpose', text: 'Having a reason to get up in the morning, like helping others, keeps you going.' },
      { title: 'Go easy on alcohol and quit smoking', text: 'Both shorten lives. Cutting back is one of the biggest gifts you can give your body.' },
    ],
    helpLine: 'Want a life that matters? Help someone else live. Right now, a person is waiting for a living kidney donor. Read their story and share it. It takes one minute, and it could save a life.',
  },
  {
    slug: 'foods-that-help-you-live-longer',
    label: 'Longevity Foods',
    title: 'Foods That Help You Live Longer',
    seoTitle: 'Foods That Help You Live Longer: 8 to Eat More Of',
    description:
      'Foods eaten most in the places where people live the longest: beans, greens, nuts, whole grains, berries, olive oil, sprouts and fermented foods. Short videos from Lauren Finkelstein.',
    intro:
      'In the places where people live the longest, meals are built on simple, real, mostly plant foods. Here are easy ones to add to the plate you already eat.',
    videos: ['unlG6UhPHpM', 'VVXYFd3R3XE', 'NCn-DD6Ui98'],
    tips: [
      { title: 'Beans and lentils', text: 'A daily staple in many of the longest-living communities. Cheap, filling and full of fiber.' },
      { title: 'Leafy greens', text: 'Kale, spinach, chard and other greens are packed with vitamins and minerals.' },
      { title: 'Sprouts', text: 'Sunflower and other sprouts are living foods you can grow on your kitchen counter.' },
      { title: 'Nuts and seeds', text: 'A small handful a day of walnuts, almonds, flax or chia.' },
      { title: 'Whole grains', text: 'Oats, brown rice and barley instead of white bread and sugar.' },
      { title: 'Berries and fruit', text: 'Colorful fruit adds fiber and sweetness without added sugar.' },
      { title: 'Olive oil', text: 'Use it in place of butter and other solid fats.' },
      { title: 'Fermented foods', text: 'Sauerkraut, kimchi and other fermented vegetables help feed good gut bacteria.' },
    ],
    helpLine: 'Good food can add years to your life. Sharing one story can add a whole lifetime to someone else\u2019s. Read about a person who needs a living kidney donor and share it today.',
  },
  {
    slug: 'how-to-improve-gut-health',
    label: 'Gut Health',
    title: 'How to Improve Gut Health Naturally',
    seoTitle: 'How to Improve Gut Health Naturally: 7 Easy Steps',
    description:
      'Easy, natural ways to improve gut health: more fiber and plants, fermented foods, water, less sugar and processed food, sleep and less stress. Short videos from Lauren Finkelstein.',
    intro:
      'Your gut is home to trillions of tiny helpers that affect digestion, energy and mood. The good news: what you eat every day can help them thrive.',
    videos: ['VVXYFd3R3XE', 'NCn-DD6Ui98', '0Ism8fM1kC0'],
    tips: [
      { title: 'Eat more fiber', text: 'Vegetables, fruit, beans, whole grains, nuts and seeds feed the good bacteria in your gut.' },
      { title: 'Eat many different plants', text: 'Try to eat lots of different plant foods each week. Variety helps your gut.' },
      { title: 'Add fermented foods', text: 'Sauerkraut, kimchi, plain yogurt and other fermented foods add helpful bacteria.' },
      { title: 'Drink water', text: 'Water helps food move through your body.' },
      { title: 'Cut back on sugar and processed food', text: 'Packaged snacks and sweets can crowd out the foods your gut loves.' },
      { title: 'Chew slowly', text: 'Digestion starts in your mouth. Slow down and enjoy your food.' },
      { title: 'Sleep and calm down', text: 'Poor sleep and stress can upset your gut. Rest helps it heal.' },
    ],
    helpLine: 'A healthy body starts on the inside. So does a kind heart. Someone is waiting for a living kidney donor right now. Read their story and share it. It takes one minute.',
  },
  {
    slug: 'how-to-reduce-inflammation-naturally',
    label: 'Inflammation',
    title: 'How to Reduce Inflammation Naturally',
    seoTitle: 'How to Reduce Inflammation Naturally: 7 Simple Ways',
    description:
      'Natural ways to help reduce inflammation: colorful plant foods, healthy fats, less sugar and processed food, movement, sleep and less stress. Short videos from Lauren Finkelstein.',
    intro:
      'Inflammation that lingers in the body is linked to many health problems. Everyday habits, starting with what is on your plate, can help calm it down.',
    videos: ['unlG6UhPHpM', 'Y4F9fmR6sXk', 'lAz7Zu5xpuk'],
    tips: [
      { title: 'Eat the rainbow', text: 'Colorful vegetables, greens and berries are full of natural plant compounds.' },
      { title: 'Choose healthy fats', text: 'Olive oil, walnuts, flax and chia seeds instead of fried food.' },
      { title: 'Cut back on sugar and white flour', text: 'Sweets, soda and white bread are some of the first things to trim.' },
      { title: 'Skip processed snacks', text: 'Make your own crunchy snacks from vegetables, nuts and seeds instead.' },
      { title: 'Move gently every day', text: 'Walking, stretching or bouncing on a rebounder keeps your body moving.' },
      { title: 'Sleep and calm stress', text: 'Rest and slow breathing help your body recover.' },
      { title: 'Talk to your doctor', text: 'If you have pain or swelling that does not go away, get it checked.' },
    ],
    helpLine: 'Taking care of your body is a gift. So is helping someone else. A person is waiting for a living kidney donor right now. Read their story and share it.',
  },
  {
    slug: 'healthy-desserts',
    label: 'Healthy Desserts',
    title: 'Healthy Desserts That Actually Taste Good',
    seoTitle: 'Healthy Desserts That Taste Good: Easy, Natural Ideas',
    description:
      'Tasty desserts made from real food: fruit, nuts, dates and seeds instead of white sugar and flour. Watch Carolyn Marin of the Ann Wigmore Institute make a healthy apple pie.',
    intro:
      'You do not have to give up dessert to eat well. Carolyn Marin, who runs the kitchen at the Ann Wigmore Institute (annwigmore.org), makes treats like apple pie from fruit, nuts and seeds.',
    videos: ['unlG6UhPHpM', 'tVcxVnwFh2M', 'VVXYFd3R3XE'],
    tips: [
      { title: 'Start with fruit', text: 'Apples, berries, bananas and mangoes are naturally sweet.' },
      { title: 'Sweeten with dates', text: 'Blended dates can stand in for white sugar in pies, bars and puddings.' },
      { title: 'Make a nut crust', text: 'Ground nuts and dates pressed into a pan make a pie crust with no white flour.' },
      { title: 'Add cinnamon and vanilla', text: 'Warm spices make fruit taste sweeter, so you need less sugar.' },
      { title: 'Try frozen fruit "ice cream"', text: 'Blend frozen bananas until creamy. That is it.' },
      { title: 'Add seeds', text: 'Chia, flax and hemp seeds add crunch and healthy fats.' },
      { title: 'Keep portions small', text: 'Even healthy desserts are a treat. Enjoy a small slice and savor it.' },
    ],
    helpLine: 'Life is sweeter when you share it. Right now, someone is waiting for a living kidney donor. Read their story and share it. It takes one minute, and it could save a life.',
  },
  {
    slug: 'raw-vegan-recipes',
    label: 'Raw Vegan Recipes',
    title: 'Raw Vegan Recipes: No Oil, No Flour, No Stove',
    seoTitle: 'Easy Raw Vegan Recipes: Oil-Free Dressing, No-Flour Pasta, Hummus',
    description:
      'Simple raw vegan recipes from the Ann Wigmore Institute in Puerto Rico: zucchini pasta, oil-free creamy dressing, hummus with no beans, pesto with no oil, and a green smoothie instead of coffee.',
    intro:
      'Carolyn Marin, who runs the kitchen at the Ann Wigmore Institute (annwigmore.org), makes everyday favorites from fresh vegetables, seeds and fruit. No oil, no flour and no stove. Here are a few to try at home.',
    videos: ['unlG6UhPHpM', 'tVcxVnwFh2M', 'VVXYFd3R3XE'],
    tips: [
      { title: 'Forget Little Italy: zucchini pasta', text: 'Spiral-cut 2 zucchini into noodles. Blend 2 cups tomatoes, 2 cups soaked sun-dried tomatoes, 1 cup carrot and 1 cup basil for the sauce.' },
      { title: 'Creamy salad dressing, no oil', text: 'Blend 1 cup mango with 1/4 cup each cilantro, yellow pepper and tomato. Pour it on your greens.' },
      { title: 'Creamy dressing, no cow required', text: 'Blend 4 avocados, 1 cucumber, 1/2 red pepper and 3 oz orange juice. Add 1 tsp dulse and cilantro to taste.' },
      { title: 'Hummus without the gas', text: 'Blend 1 zucchini, 2 tsp lemon juice, 1 tsp each celery and leek powder, 2 tsp soaked flax and 3/4 cup soaked almonds.' },
      { title: 'Oil-free pesto that is still creamy', text: 'Blend 1 cup almond cream (soaked almonds blended with water), 1 cup baby spinach and 1 cup basil.' },
      { title: 'Skip your morning coffee', text: 'Soak 2 tbsp chia seeds in 1 cup water for 4 hours. Blend with 2 stalks celery, a bit of ginger, 1 to 3 cups berries and 2 cups baby greens.' },
      { title: 'The sweetest, healthiest sauce', text: 'Blend 2 carrots, 1 zucchini, 1/2 cup chives, 2 stalks celery and 1/2 cup water. Add 1/3 cup ginger juice.' },
    ],
    helpLine: 'Food is nature\u2019s medicine. Right now, someone is waiting for a living kidney donor. Read their story and share it. It takes one minute, and it could save a life.',
  },
  {
    slug: 'healthy-smoothie-recipes',
    label: 'Healthy Smoothies',
    title: 'Healthy Smoothie Recipes: Easy, Green and Naturally Sweet',
    seoTitle: 'Healthy Smoothie Recipes: Easy Green Smoothies, No Added Sugar',
    description:
      'Easy healthy smoothie recipes made from fruit, leafy greens and seeds. No added sugar, no powders. Simple ideas from the kitchen of the Ann Wigmore Institute.',
    intro:
      'A good smoothie is breakfast in a glass. Carolyn Marin, who runs the kitchen at the Ann Wigmore Institute (annwigmore.org), blends fruit, leafy greens and seeds. No added sugar and no powders. Here are easy ones to try.',
    videos: ['VVXYFd3R3XE', 'unlG6UhPHpM', 'tVcxVnwFh2M'],
    tips: [
      { title: 'Green smoothie instead of coffee', text: 'Soak 2 tbsp chia seeds in 1 cup water for 4 hours. Blend with 2 stalks celery, a bit of ginger, 1 to 3 cups berries and 2 cups baby greens.' },
      { title: 'Berry smoothie', text: 'Blend 2 cups berries with 1 banana and a cup of water. Frozen berries make it thick and cold.' },
      { title: 'Start with greens you cannot taste', text: 'Baby spinach blends in smoothly. A handful turns any fruit smoothie green without changing the flavor much.' },
      { title: 'Sweeten with fruit, not sugar', text: 'A ripe banana, a mango or a couple of dates make a smoothie sweet with no added sugar.' },
      { title: 'Make it creamy with no milk', text: 'Blend soaked almonds or seeds with water, or add half an avocado.' },
      { title: 'Add seeds', text: 'Chia, flax and hemp seeds add healthy fats and keep you full longer.' },
      { title: 'Drink it fresh', text: 'Smoothies taste best right after you make them. Sip slowly and enjoy it.' },
    ],
    helpLine: 'Food is nature\u2019s medicine. Right now, someone is waiting for a living kidney donor. Read their story and share it. It takes one minute, and it could save a life.',
  },
  {
    slug: 'sugar-free-desserts',
    label: 'Sugar-Free Desserts',
    title: 'Sugar-Free Desserts: Sweet Treats With No Added Sugar',
    seoTitle: 'Sugar-Free Desserts: Easy Treats With No Added Sugar',
    description:
      'Easy desserts with no added sugar, sweetened only with fruit and dates. Berry sorbet, banana "ice cream", fruit pie and more from the Ann Wigmore Institute kitchen.',
    intro:
      'You can have dessert without white sugar. Carolyn Marin, who runs the kitchen at the Ann Wigmore Institute (annwigmore.org), makes treats sweetened only by fruit and dates. Here are simple ones to try at home.',
    videos: ['unlG6UhPHpM', 'tVcxVnwFh2M', 'VVXYFd3R3XE'],
    tips: [
      { title: 'Berry sorbet', text: 'Blend 2 cups frozen berries until smooth. Eat it right away or freeze it for a firmer sorbet.' },
      { title: 'Banana "ice cream"', text: 'Blend frozen bananas until creamy. No sugar, no cream. Add cinnamon or berries if you like.' },
      { title: 'Sweeten with dates', text: 'Blended dates can stand in for white sugar in pies, bars and puddings.' },
      { title: 'Fruit pie with a nut crust', text: 'Press ground nuts and dates into a pan, then fill with sliced apples or berries.' },
      { title: 'Use spices for sweetness', text: 'Cinnamon, vanilla and nutmeg make fruit taste sweeter, so you do not miss the sugar.' },
      { title: 'Read the label', text: '"Sugar-free" packaged desserts often use artificial sweeteners. Whole fruit is the simplest choice.' },
      { title: 'Keep portions small', text: 'Even a healthy dessert is a treat. Enjoy a small serving and savor it.' },
    ],
    helpLine: 'Life is sweeter when you share it. Right now, someone is waiting for a living kidney donor. Read their story and share it. It takes one minute, and it could save a life.',
  },
  {
    slug: 'no-bake-desserts',
    label: 'No-Bake Desserts',
    title: 'Healthy No-Bake Desserts: No Oven, No White Sugar',
    seoTitle: 'Healthy No-Bake Desserts: Easy Treats With No Oven',
    description:
      'Easy healthy no-bake desserts made from fruit, nuts, dates and seeds. No oven, no white flour, no white sugar. Ideas from the Ann Wigmore Institute kitchen.',
    intro:
      'You do not need an oven to make a great dessert. Carolyn Marin, who runs the kitchen at the Ann Wigmore Institute (annwigmore.org), makes pies, bites and treats from fruit, nuts and seeds, with no baking at all.',
    videos: ['unlG6UhPHpM', 'tVcxVnwFh2M', 'VVXYFd3R3XE'],
    tips: [
      { title: 'Pumpkin seed bites', text: 'Blend 1 cup pumpkin seeds with 1 to 2 ripe bananas. Roll into small balls and chill.' },
      { title: 'No-bake pie crust', text: 'Pulse nuts and dates until sticky, then press into a pie dish. No flour and no oven.' },
      { title: 'No-bake apple pie', text: 'Fill the nut crust with thin apple slices tossed with cinnamon and blended dates. Chill before serving.' },
      { title: 'Date and nut bites', text: 'Blend dates with nuts or seeds, roll into balls, and roll them in shredded coconut.' },
      { title: 'Frozen banana treats', text: 'Slice bananas, top with a little nut butter, and freeze for an easy bite-size treat.' },
      { title: 'Chia pudding', text: 'Stir chia seeds into almond milk and let it sit until thick. Top with fresh fruit.' },
      { title: 'Chill, do not bake', text: 'A few hours in the fridge or freezer sets most no-bake desserts.' },
    ],
    helpLine: 'Life is sweeter when you share it. Right now, someone is waiting for a living kidney donor. Read their story and share it. It takes one minute, and it could save a life.',
  },
  {
    slug: 'healthy-cereal',
    label: 'Healthy Cereal',
    title: 'Forget the Granola: A Healthy Homemade Cereal',
    seoTitle: 'Healthy Cereal: Homemade Buckwheat Cereal, No Added Sugar',
    description:
      'Forget the granola. This homemade buckwheat cereal has no added sugar and no nuts: sprouted buckwheat, berries and a little water. A recipe from the Ann Wigmore Institute kitchen.',
    intro:
      'Most boxed cereals and store granolas are full of added sugar. Carolyn Marin, director of the Ann Wigmore Institute (annwigmore.org), quit boxed cereal and makes her own from sprouted buckwheat and fresh berries. It takes a few minutes.',
    videos: ['buckwheat-cereal'],
    tips: [
      { title: 'The recipe', text: 'Blend 1 cup sprouted buckwheat with 1/4 cup water and 1 cup berries to the texture you like. Eat it fresh.' },
      { title: 'Sprout the buckwheat', text: 'Soak raw buckwheat groats in water for about 30 minutes, rinse, and let them sit for a day until tiny tails appear. Rinse well before using.' },
      { title: 'Make it crunchy', text: 'Spread leftovers thin and dry them at a low temperature for a crunchy cereal you can keep in a jar.' },
      { title: 'Why buckwheat', text: 'Buckwheat gives you fiber, protein and magnesium, and it has no gluten. Despite the name, it is not wheat.' },
      { title: 'Sweeten with fruit', text: 'Berries, banana or a few dates make it sweet, so you do not need sugar.' },
      { title: 'Add almond milk', text: 'Pour homemade almond milk over it for a breakfast that feels like cereal, without the box.' },
      { title: 'Read the box', text: 'Many "healthy" granolas list sugar, honey or syrup near the top. Homemade lets you know exactly what is in your bowl.' },
    ],
    helpLine: 'Start your day by helping someone. Right now, someone is waiting for a living kidney donor. Read their story and share it. It takes one minute, and it could save a life.',
  },
]

export function getHealthTopic(slug: string) {
  return HEALTH_TOPICS.find((t) => t.slug === slug)
}
