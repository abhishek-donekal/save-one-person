// Urgent requests that ship with the site instead of living in Supabase.
// They show on /urgent-requests and their own /urgent-requests/[slug] page
// unless a database row with the same slug exists, which takes precedence.
export const FEATURED_REQUESTS = [
  {
    id: 'featured-riyanshi-das',
    slug: 'riyanshi-das',
    patient_name: 'Riyanshi Das',
    title: '12-Year-Old Riyanshi Das of Georgia Needs a Living Kidney Donor',
    medical_condition: 'FSGS (Focal Segmental Glomerulosclerosis), Kidney Failure',
    story_text: `💛 SAVE ONE PERSON ALERT: Riyanshi Das, 12, needs a living kidney donor.

Riyanshi is a 7th grader at North Forsyth Middle School in Georgia. She loves to laugh and play with her friends, and making new friends is her favorite thing to do. She also loves reading books and crafting.

Back in India, Riyanshi was diagnosed with nephrotic syndrome in 2022. Her kidney disease is caused by FSGS, a rare condition that leaves scar tissue in the kidneys. Since then her kidney function has gotten much worse, and now both of her kidneys are failing. She has been referred for a transplant evaluation.

Her illness keeps her from doing the normal things other kids do. She can't eat the foods she loves, like pizza or burgers, and because her kidneys can't filter properly, she is having problems with her bones and her growth.

In her own words: "I want to go back to my normal life where I can roam around with my friends, play tennis with them, play pickleball and all the other things I like to do."

🩺 HOW YOU CAN HELP RIYANSHI

1. Get screened with the National Kidney Registry at nkr.org/KKP525. Starting the screening does not commit you to donating.

2. You don't have to be her match. Through the National Kidney Registry, you can donate on Riyanshi's behalf and she receives a compatible kidney through a paired exchange.

3. Can't donate? Please share Riyanshi's story. Just by sharing it, you could put it in front of the person who can save her life.

Source: Riyanshi's National Kidney Registry page, nkr.org/KKP525, shared with Save One Person by her mother.`,
    image_url: '/images/urgent/riyanshi-das.jpg' as string | null,
    donor_form_url: 'https://nkr.org/KKP525',
    donor_form_label: "Be Riyanshi's Living Kidney Donor (NKR screening) →",
    social_other: 'https://nkr.org/KKP525',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-james-ellsworth',
    slug: 'james-ellsworth',
    patient_name: 'James Ellsworth',
    title: 'River Guide James Ellsworth, 58, Needs a Living Kidney Donor',
    medical_condition: 'Polycystic Kidney Disease (Stage 4 Chronic Kidney Disease)',
    story_text: `💛 SAVE ONE PERSON ALERT: James Ellsworth, 58, needs a living kidney donor.

James has spent almost 40 years guiding people down wild rivers, exploring remote wilderness and sharing the beauty of this planet. He is a father, a son, a brother and a fiancé, and he still has so much love to give: being there for his daughters, meeting his future grandchildren, and many more years of kindness and connection.

Three years ago James learned he has a genetic condition called polycystic kidney disease (PKD). It has gradually damaged his kidneys, and he is now living with stage 4 chronic kidney disease. He is facing dialysis and needs a kidney transplant within the next 1 to 2 years. Because of genetic and other health issues in his family, the people closest to him can't donate. He is on the waiting list for a deceased-donor kidney, but that can take up to 10 years.

In his words: "I've spent much of my life learning how to navigate wild rivers. Now I'm learning to navigate something entirely different: uncertainty, vulnerability, and the willingness to open my heart and ask for help."

🩺 HOW YOU CAN HELP JAMES

1. Get screened with the National Kidney Registry at nkr.org/XCV289. Starting the screening does not commit you to donating.

2. You don't have to be his match. Through the National Kidney Registry, you can donate on James's behalf and he receives a compatible kidney through a paired exchange or the Voucher Program.

3. The cost of donor testing and surgery is covered, and the NKR's Donor Shield program may help with travel and lost wages.

4. Can't donate? Please share James's story. Just by sharing it, you could put it in front of the person who can save his life.

Source: James's National Kidney Registry page, nkr.org/XCV289.

No one should die because their story wasn't told.`,
    image_url: '/images/urgent/james-ellsworth.jpg' as string | null,
    donor_form_url: 'https://nkr.org/XCV289',
    donor_form_label: "Be James's Living Kidney Donor (NKR screening) →",
    social_other: 'https://nkr.org/XCV289',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-mason-burke',
    slug: 'mason-burke',
    patient_name: 'Mason Burke',
    title: '2-Year-Old Mason Burke of Las Vegas, Nevada Needs a Living Kidney Donor',
    medical_condition: 'Renal Dysplasia (Stage 4 Chronic Kidney Disease)',
    story_text: `💛 Mason Burke, 2 years old, needs a living kidney donor.

Mason is a happy, adventurous little boy from Las Vegas, Nevada. He was born with renal dysplasia, a condition that affects how the kidneys develop. When he was only a few months old, a virus led to hospital bloodwork and an ultrasound that showed both of his kidneys were smaller than normal.

Today Mason has stage 4 chronic kidney disease. He takes medication three times a day and has bloodwork every month. So far he has avoided dialysis, and his family's hope is a preemptive transplant from a living kidney donor. His mom and dad are not able to donate.

His mom, Shannen, says: "This is his entire life. This is all he'll ever know." Because he is so young, he will likely need more than one transplant in his lifetime.

Mason adores his big brothers and runs around like he has all the energy in the world. "I will take all the energy he's got," Shannen says.

🩺 HOW YOU CAN HELP MASON

1. Get screened to be his living kidney donor. Mason's transplant team is at Lucile Packard Children's Hospital Stanford. To register as his donor, call transplant coordinator Johanna Smith at 650-724-8236. Starting the screening does not commit you to donating.

2. Not a match? Through a paired kidney exchange, you can donate to someone else while another person donates to Mason.

3. Can't donate? Please share Mason's story. His family says you don't have to be the one who can help: sharing his story could put it in front of someone who is.

Mason's family shares updates in the Facebook group "Mighty Mason needs a Kidney."

As reported by 8 News Now (KLAS), December 4, 2026.

No one should die because their story wasn't told.`,
    image_url: '/images/urgent/mason-burke.jpg' as string | null,
    donor_form_url: 'https://kidneysforkids.org/kidney-stories/mason-burke/',
    donor_form_label: "Be Mason's Living Kidney Donor →",
    contact_phone: '650-724-8236',
    social_other: 'https://www.facebook.com/groups/1615738413401675',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-walker-danek',
    slug: 'walker-danek',
    patient_name: 'Walker Danek',
    title: '19-Month-Old Walker Danek of East Longmeadow, Massachusetts Needs a Living Kidney Donor',
    medical_condition: 'Stage 4 Chronic Kidney Disease',
    story_text: `💛 PERSON OF THE WEEK: Walker Danek, 19 months old, needs a living kidney donor.

Walker is a little boy from East Longmeadow, Massachusetts. Doctors first saw a problem with his kidneys at his mom's 20-week ultrasound, before he was born. Today he has stage 4 chronic kidney disease, close to stage 5. He takes several medications every day, relies partly on a feeding tube, and isn't walking yet.

His doctors say he could need a kidney transplant within about six months, before his second birthday, and he may need dialysis first.

His mom, Courtney, says he is "the happiest, happiest kid." A transplant, she says, "would be like our Christmas miracle."

🩺 HOW YOU CAN HELP WALKER

1. Get screened to be his living kidney donor. Fill out the free, confidential screening form (button above). Starting the screening does not commit you to donating.

2. Who can donate: donors must be 18 or older. Walker's blood type is AB, so people of ANY blood type may be able to help.

3. Not a match? Through a paired kidney exchange, you can donate to someone else while another person donates to Walker.

4. Can't donate? Please share Walker's story. Someone you know could be his match.

As reported by Western Mass News (WGGB/WSHM), November 25, 2026.

No one should die because their story wasn't told.`,
    image_url: '/images/urgent/walker-danek.jpg' as string | null,
    donor_form_url: 'https://hhchealth.donorscreen.org/new-dash/register/now',
    donor_form_label: "Be Walker's Living Kidney Donor →",
    social_other: 'https://www.westernmassnews.com/2026/11/25/east-longmeadow-family-asks-help-finding-suitable-kidney-donor-their-toddler/',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-mariame-guilavogui',
    slug: 'mariame-guilavogui',
    patient_name: 'Mariame Guilavogui',
    title: 'College Student Mariame Guilavogui Needs a Living Kidney Donor',
    medical_condition: 'Kidney Failure',
    story_text: `💛 Mariame Guilavogui, a young college student, needs a living kidney donor.

In her own words:

"I am a young college student living with kidney failure and urgently searching for a living kidney donor. My life currently revolves around dialysis three times a week, frequent hospitalizations, and the uncertainty of my future. Unfortunately, my immediate family members are not compatible matches.

I dream of finishing college, becoming a physician assistant, traveling, and watching my younger siblings grow. A kidney transplant would give me the opportunity to reclaim my independence and dream about my future again."

🩺 HOW YOU CAN HELP MARIAME

1. Get screened to be her living kidney donor. Mariame's transplant team is at Penn Medicine. Fill out Penn's free, confidential screening form (button above), or call Penn Medicine at 215-662-6200. You can also apply through Lehigh Valley Health Network's living donor referral: https://www.lvhn.org/livingdonor. Starting the screening does not commit you to donating.

2. Mariame's blood type is O+. The transplant team will tell you if you could be a match.

3. Not a match? Through a paired kidney exchange, you can donate to someone else while another person donates to Mariame.

4. Can't donate? Please share Mariame's story. Someone you know could be her match.

No one should die because their story wasn't told.`,
    image_url: '/images/urgent/mariame-guilavogui-photo.jpg' as string | null,
    donor_form_url: 'http://penntransplant.donorscreen.org',
    donor_form_label: "Be Mariame's Living Kidney Donor (Penn Medicine) →",
    contact_email: 'f.diallo68@icloud.com',
    contact_phone: null as string | null,
    social_other: null as string | null,
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-gavin-durham',
    slug: 'gavin-durham',
    patient_name: 'Gavin Durham',
    title: '13-Year-Old Gavin Durham of Randleman, North Carolina Needs a Living Kidney Donor',
    medical_condition: 'FSGS Nephrotic Syndrome',
    story_text: `💛 PERSON OF THE WEEK: Gavin Durham, 13, needs a living kidney donor.

Gavin is a 13-year-old boy from Randleman, North Carolina. He has FSGS nephrotic syndrome, a kidney disease that has left significant scarring in both of his kidneys. He did not respond to the steroids meant to put his disease in remission, and his doctors now say he will need a kidney transplant, likely within the next six months.

Gavin's parents and aunt have already been tested. None of them is a match.

His mother, Heather Mains, is now asking the world for help: "Here I am today, as a mother, asking the world to help save my son."

Gavin was born at just 30 weeks, weighing three pounds, and spent months in the NICU. He has been through multiple surgeries and treatments, and today he takes up to 15 medications a day. His mom says he rarely complains and stays strong. His doctors have told the family that a transplant would make him feel like a new person.

🩺 HOW YOU CAN HELP GAVIN

1. Get screened to be his living kidney donor. Gavin's transplant team is at Duke Health. Fill out Duke's free, confidential living-donor screening form (button above) to see if you might qualify.

2. Who can donate: donors must be 18 or older, with blood type B or O (positive or negative).

3. Can't donate? Please share Gavin's story. Someone you know could be his match.

Gavin's family shares updates on the Facebook page "COTA for Gavin's fight."

As reported by FOX8 WGHP, November 19, 2026.

No one should die because their story wasn't told.`,
    image_url: '/images/urgent/gavin-durham.jpg' as string | null,
    donor_form_url: 'https://redcap.duke.edu/redcap/surveys/?s=9EHPAAPMFM',
    donor_form_label: "Be Gavin's Living Kidney Donor (Duke Health) →",
    social_other: 'https://cota.org/cotaforgavinsfight',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-deomat',
    slug: 'deomat',
    patient_name: 'Deomat',
    title: 'A Father of Two Is Running Out of Time: 38-Year-Old Deomat’s Kidney Function Falls Below 13%',
    medical_condition: 'Stage 5 Chronic Kidney Disease (ADPKD)',
    story_text: `💔 A FATHER OF TWO IS RUNNING OUT OF TIME: One living donor could give Deomat more years with his children.

🙏 He is just 38 years old. He is a husband, a father of two, and a man who simply wants to be there as his children grow up. But a devastating kidney disease is threatening the future he dreams of sharing with them.

Meet Deomat, a 38-year-old father battling Stage 5 Chronic Kidney Disease (CKD) caused by Autosomal Dominant Polycystic Kidney Disease (ADPKD).

For more than 16 years, Deomat has been living with this progressive genetic condition. Today, his kidney function has fallen to less than 13%. His condition continues to deteriorate, and he expects to begin dialysis soon.

His family is now urgently searching for a living kidney donor—someone who could give him the opportunity to receive a transplant and enjoy more healthy years with his loved ones.

💚 For Deomat, this is about more than a kidney transplant. It is about seeing his children celebrate birthdays, witnessing their milestones, sharing family moments, and being present for the future they deserve together.

🩺 16 YEARS OF FIGHTING — NOW FACING STAGE 5 KIDNEY DISEASE

Deomat's own account of his medical journey reveals the seriousness of his condition:

💔 Diagnosis: Autosomal Dominant Polycystic Kidney Disease (ADPKD).

⏳ 16+ years of illness: He has been battling PKD for more than 16 years.

🩺 Critical kidney function: His kidney function has dropped below 13%.

🚨 Stage 5 CKD: He is now in the most advanced stage of chronic kidney disease.

🏥 Dialysis approaching: His kidney function continues to decline, and he expects to begin dialysis soon.

💙 A transplant is his hope: A successful kidney transplant could offer him more healthy years with his family.

💡 YOU DON'T HAVE TO BE A DIRECT MATCH TO HELP DEOMAT!

Here is something many people don't know: You may be able to help someone receive a kidney even if your blood type or tissue compatibility does not match theirs.

Through the National Kidney Registry (NKR), Deomat's family is exploring two possible pathways:

1. Paired Kidney Exchange: A willing donor who is incompatible with Deomat may donate to another compatible recipient. In exchange, Deomat may receive a compatible kidney from another donor in the exchange network. This can open up possibilities that a direct donation might not offer.

2. NKR Voucher Program: A donor may be able to donate a kidney now on Deomat's behalf. Under the applicable voucher arrangements, Deomat may receive priority access to a future compatible living-donor kidney if the program's requirements are met. This provides another potential pathway for helping him.

💚 Please don't assume that your blood type makes you ineligible to help. Registering your interest allows the transplant professionals to determine what options may be available.

📢 HOW YOU CAN HELP — BECOME PART OF DEOMAT'S STORY

Deomat's family is reaching beyond their immediate circle because his genetic condition means that family members carrying the same gene cannot donate. They are appealing to compassionate strangers, friends, colleagues, and communities to help find a suitable living donor.

❤️ Consider becoming a living donor: If you are interested, learn about the process through the National Kidney Registry.

🤝 Explore the voucher program: Even if you cannot donate directly to Deomat, another donation pathway may be possible.

📲 Share his story: Your post could reach someone who is willing to consider donation.

💌 Spread the message: Send this appeal to friends, family, professional networks, and community groups.

📞 OFFICIAL MEDICAL DONOR REGISTRATION & CONTACT DETAILS

Patient: Deomat
Age: 38 years
Medical condition: Autosomal Dominant Polycystic Kidney Disease (ADPKD)
Current condition: Stage 5 Chronic Kidney Disease
Kidney function: Less than 13%
Required treatment: Living kidney transplant

🔗 Direct donor registration and information: https://www.nkr.org/VAK634

🏥 Organization: National Kidney Registry (NKR)

💚 Donation pathways: Direct donation, paired kidney exchange, and potentially the Voucher Program.

Financial support for donors, according to Deomat's family:

His health insurance covers the medical costs associated with living donation.

Assistance is available for certain transplant-related expenses.

Eligible donors may also have access to NKR Donor Shield protections, which can provide assistance with certain expenses, including travel and lost wages, subject to program terms.

All potential donors undergo independent medical and psychosocial evaluation. Living donation is voluntary, and the transplant team will explain the risks, benefits, and applicable financial protections before any decision.

💔 IMAGINE THE YEARS HE STILL WANTS TO SHARE WITH HIS CHILDREN

At just 38, Deomat should be looking forward to years of family adventures, celebrations, and watching his children grow into adulthood. Instead, he is facing the reality of advanced kidney disease and an uncertain future.

His greatest wish is not complicated. He wants more birthdays with his children. More family photographs. More ordinary days that most of us take for granted.

🙏 Somewhere, there may be a person who is willing to consider becoming his living kidney donor. That person may be among your friends, relatives, colleagues, or even someone who sees this for the first time.

We may not all be able to donate a kidney, but we can all help spread the word.

💚 PLEASE SHARE DEOMAT'S STORY. YOUR SHARE COULD REACH THE PERSON WHO CHANGES HIS FUTURE.

One donor. One transplant. More precious years with his children.

#KidneyDonorNeeded #DeomatNeedsAKidney #LivingKidneyDonor #KidneyTransplant #ADPKD #PolycysticKidneyDisease #Stage5CKD #KidneyFailure #NationalKidneyRegistry #NKR #VoucherProgram #PairedKidneyExchange #GiftOfLife #SaveALife #FatherOfTwo #SpreadHope #ShareToSaveALife`,
    image_url: '/images/urgent/deomat.jpg' as string | null,
    social_other: 'https://www.nkr.org/VAK634',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-karen-zabriskie',
    slug: 'karen-zabriskie',
    patient_name: 'Karen Zabriskie',
    title: 'Diagnosed at 17, Still Fighting at 56: Could You Be Karen’s Lifesaving Kidney Donor?',
    medical_condition: 'Polycystic Kidney Disease',
    story_text: `🙏 After nearly four decades of battling kidney disease, Karen Zabriskie is hoping that one compassionate person will help change her story.

For 39 years, Karen Zabriskie has lived with polycystic kidney disease (PKD), a hereditary condition that causes cysts to develop in the kidneys and can eventually lead to kidney failure.

Diagnosed at just 17 years old, Karen is now 56 and searching for a living kidney donor. Her story, reported by Morris Focus on June 21, 2026, is a powerful reminder that behind every transplant appeal is a person hoping for more time, more memories, and another chance at life.

💙 Karen is not asking for sympathy. She is hoping for a chance to live. And the person who could help her may be someone she has never met.

🩺 KAREN ZABRISKIE’S STORY: 39 YEARS OF COURAGE AND HOPE

💔 A diagnosis at 17: Karen has lived with PKD for almost four decades.

🕊️ A critical search: At 56, she needs a living kidney donor.

🏥 Seeking a transplant: She is listed through the Renewal Program and at Cooperman Barnabas Medical Center in Livingston, New Jersey.

🤝 A donor does not always have to be a relative: Eligible strangers may also donate, subject to medical evaluation.

💙 Not a direct match? There may still be an option: Kidney-paired donation can sometimes help when a willing donor is incompatible with the intended recipient.

📞 HOW TO DONATE A KIDNEY TO KAREN ZABRISKIE

1. Renewal Program: fill out the donor questionnaire at renewal.org/R26816

2. Cooperman Barnabas Medical Center, Living Donor Program: call Alyson at (973) 322-5028, or visit cbmclivingdonor.org

Please confirm with the program that it is still accepting inquiries for Karen before going ahead. Potential donors should get independent medical advice and go through formal screening before making any decision.

📢 HOW YOU CAN HELP KAREN FIND HER MATCH

You may not be able to donate a kidney yourself, but you can still help her appeal reach someone who might.

❤️ Consider living donation: learn about the process through Karen’s transplant team.

📲 Share her story with friends, family, colleagues and community groups.

🌎 Spread awareness: a single share could help connect Karen with someone willing to explore donation.

💌 Imagine living with a serious illness for nearly four decades and continuing to hope that the right person will come forward. For Karen, a kidney donor could mean new possibilities, precious time with loved ones, and memories that might otherwise remain uncertain.

🙏 We cannot promise a miracle. But we can help a story of hope reach more people. Please share Karen Zabriskie’s story. Someone in your circle may be willing to learn about living kidney donation, and that first conversation could be the beginning of something extraordinary.

One story. One compassionate decision. One chance to make a difference.

#KarenZabriskie #KidneyDonor #LivingKidneyDonor #PKD #OrganDonation #MorrisCountyNJ`,
    image_url: '/images/urgent/karen-zabriskie.jpg' as string | null,
    contact_phone: '(973) 322-5028',
    social_other: 'https://renewal.org/R26816',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: "featured-cristian-butler",
    slug: "cristian-butler",
    patient_name: "Cristian Butler",
    title: "21-Year-Old Cristian Butler from Dallas Needs a Living Kidney Donor",
    medical_condition: "Kidney Failure (FSGS)",
    story_text: `URGENT SAVE ONE ALERT

A mother’s plea. A young man’s future. Could you be the miracle he’s waiting for?

At just 21 years old, Cristian Butler should be enjoying college and planning his future. Instead, he is fighting kidney failure.

Diagnosed as a teenager with focal segmental glomerulosclerosis (FSGS), Cristian now has stage 5 kidney disease and is receiving dialysis. According to his family’s recent appeal, his kidney function is down to approximately 7%.

His mother, Michelle Butler, is searching for a living kidney donor who could give her son a chance at a healthier future.

Someone reading this could be the person who changes his life.

Read Cristian’s story on WFAA: https://www.wfaa.com/article/news/health/asking-god-every-day-for-a-miracle-dallas-man-searches-for-kidney-donor/287-87aff619-764a-41ee-a573-08285d2df3aa

Could you consider becoming a living kidney donor? All donor screening and medical decisions are made independently by qualified transplant professionals. Contact the family through their public appeal (link below) for information about how to inquire.

CAN’T DONATE? PLEASE SHARE THIS STORY WITH THREE PEOPLE.

If you’re unable to donate a kidney, please support Save One Person in sharing urgent stories about people who need living organ donors.`,
    image_url: "https://saveoneperson.org/wp-content/uploads/2026/10/CRISITIAN.jpeg" as string | null,
    social_other: "https://www.facebook.com/michelle.butler.940733/posts/thank-you-friends-and-family-for-sharing-my-sons-story-we-are-praying-and-believ/122334743642068896/",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-justin-lepri",
    slug: "justin-lepri",
    patient_name: "Justin Lepri",
    title: "19-Year-Old Justin Lepri Needs a Living Kidney Donor",
    medical_condition: "Stage 5 Kidney Failure",
    story_text: `💚 19-YEAR-OLD JUSTIN LEPRI NEEDS A KIDNEY — COULD SOMEONE READING THIS BE HIS LIFELINE?

Just weeks after celebrating one of the biggest milestones of his young life, 19-year-old Justin Lepri of St. Augustine, Florida, found himself facing a devastating medical crisis.

In May, Justin was looking forward to graduating from Nease High School in Ponte Vedra Beach. Instead, he was hospitalized.

After nearly two weeks in the hospital and extensive testing, doctors discovered that a rare genetic disorder had silently damaged his kidneys, leaving Justin with advanced Stage 5 kidney failure.

💔 Now, this young man needs a kidney transplant, and his family is urgently searching for a living kidney donor.

🎓 FROM GRADUATION TO A FIGHT FOR HIS FUTURE

Justin’s family describes him as creative and artistic 🎨, passionate about photography and videography 📸, someone who loves nature and the outdoors 🌲, kind-hearted, funny and resilient ❤️ — a young man with dreams, adventures and milestones still ahead of him ✨.

Despite his illness, Justin still walked across the graduation stage only days after returning home from the hospital. His teachers even visited him in the hospital with gifts and encouraging messages.

His mother, Madelin Lepri, says Justin’s illness does not define him — and his family is determined to help him move forward.

🩺 JUSTIN IS NOW ON THE NATIONAL KIDNEY TRANSPLANT WAITING LIST

His family is searching for a living donor because a living-donor transplant could shorten the wait for a kidney. His medical team has encouraged the family to search for a donor before dialysis becomes necessary.

🩸 WHO CAN CONSIDER DONATING?

According to the family’s published appeal, potential donors should be 18 or older, be in good physical and mental health, have blood type A or O, and be willing to undergo the transplant center’s confidential medical evaluation.

You don’t have to assume you’re a match — the transplant team makes that determination through medical testing. Completing the initial questionnaire does not obligate you to donate, and Justin’s family emphasizes there is no pressure or expectation.

❤️ WHAT IF YOU DON’T KNOW JUSTIN?

That’s okay. A living kidney donor can be someone who comes forward after learning his story. And if a potential donor isn’t directly compatible, UF Health has a kidney-paired-donation program that can link incompatible pairs with other pairs.

📞 HOW TO BECOME A POTENTIAL DONOR FOR JUSTIN

🏥 Transplant Center: UF Health Shands Transplant Center, Gainesville, Florida

📝 Start with the UF donor questionnaire: https://redcap.ctsi.ufl.edu/redcap/surveys/?s=XNCTAY4CHJDHM44

☎️ UF Health Kidney Transplant Program: 352-273-8821

📧 Email: neph@medicine.ufl.edu

📍 1600 SW Archer Road, Gainesville, FL 32610

The transplant team — not the family — will determine whether a potential donor is medically eligible.

🙏 IF YOU CAN’T DONATE, PLEASE SHARE JUSTIN’S STORY

Share this story, post it on social media, and send it to friends, colleagues and family. You may not be Justin’s donor, but someone you know might be.

💚 Graduation was supposed to be the beginning of Justin’s next chapter. Let’s help him have a future filled with more photographs, more adventures, more laughter and more milestones.

🩵 ONE DONOR COULD CHANGE THE COURSE OF HIS LIFE.

#KidneyForJustin #HelpJustin #LivingKidneyDonor #DonateLife`,
    image_url: "https://saveoneperson.org/wp-content/uploads/2026/09/justin.jpeg" as string | null,
    contact_phone: "352-273-8821",
    contact_email: "neph@medicine.ufl.edu",
    social_other: "https://redcap.ctsi.ufl.edu/redcap/surveys/?s=XNCTAY4CHJDHM44",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-sofia-de-la-lastra",
    slug: "sofia-de-la-lastra",
    patient_name: "Sofia De La Lastra",
    title: "12-Year-Old Sofia Is Fighting to Get Her Childhood Back",
    medical_condition: "Kidney Failure (ANCA Vasculitis & Anti-GBM)",
    story_text: `The Story of Melina Sofia Lynn De La Lastra

What began as what seemed like an ordinary illness rapidly turned into a medical nightmare.

After Sofia became seriously ill in 2025, doctors discovered that her kidneys were failing. She endured hospitalizations and extensive testing before being diagnosed with two autoimmune conditions: ANCA vasculitis and Anti-GBM (Goodpasture disease).

THE DIALYSIS

Today, Sofia is receiving dialysis at home seven days a week. Dialysis is keeping her alive — but a transplant can give her the chance to get back to something every child deserves: school, friends and sleepovers, normal days, time with her family, and a childhood beyond dialysis.

CONSIDER BEING A DONOR?

Sofia can potentially receive a kidney directly from a compatible O+ or O− donor. Potential donors must be medically evaluated by the transplant team.

You do not need to know Sofia personally. You do not need to assume you are a match. And getting screened does not mean you are obligated to donate.

HOW TO HELP SOFIA

Sofia’s transplant hospital: Children’s Hospital of The King’s Daughters (CHKD), Norfolk, Virginia

Donor information/contact: kidney4sofia@gmail.com

Recipient: Melina Sofia Lynn De La Lastra (date of birth October 15, 2013)

NOT A MATCH?

Please don’t rule yourself out just because your blood type is different. Through kidney paired exchange, a person who isn’t directly compatible with Sofia may still be able to donate a kidney to another compatible recipient, allowing Sofia to receive a compatible kidney in return.

One story can reach millions. One introduction can save a life. One act of generosity can change a family’s future forever.`,
    image_url: "https://saveoneperson.org/wp-content/uploads/2026/09/sofia-1.jpeg" as string | null,
    contact_email: "kidney4sofia@gmail.com",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-ethan-hackney",
    slug: "ethan-hackney",
    patient_name: "Ethan Hackney",
    title: "A Six-Year-Old Is Waiting for Someone to Be His Miracle",
    medical_condition: "Congenital Nephrotic Syndrome",
    story_text: `Ethan Hackney, a 6-year-old boy from Herring Cove, Nova Scotia, was diagnosed at two weeks old with congenital nephrotic syndrome, a rare kidney condition.

His kidney function has fallen dramatically — from 77% to 24%.

Because Ethan is a young child, doctors are seeking an adult donor under 40. The donor needs to have Type O blood — O positive or O negative.

LIVING KIDNEY DONOR PROGRAM

Nova Scotia Health — Legacy of Life: https://www.nshealth.ca/clinics-programs-and-services/legacy-life

Living Kidney Donor Coordinator: 902-473-5501

KIDNEY PAIRED DONATION

If you are not directly compatible with Ethan, Kidney Paired Donation may provide another potential pathway.

YOU DON’T HAVE TO KNOW ETHAN TO HELP

You may not be able to donate, but you can still help this little boy’s story travel: share Ethan’s story with friends and family, forward it to people across Canada, talk about living kidney donation with people who may be eligible, and keep Ethan and his family in your thoughts and prayers.

Sometimes the person who can help is not a relative or close friend. Sometimes they’re simply someone who heard the story and decided to learn more.

ONE LITTLE BOY. ONE EXTRAORDINARY NEED. ONE POSSIBLE MIRACLE.

Ethan has spent his entire life fighting a disease he never chose. Now his parents are asking Canadians to help them find the person who might be able to give him something priceless: more time to simply be a kid.`,
    image_url: null as string | null,
    contact_phone: "902-473-5501",
    social_other: "https://www.nshealth.ca/clinics-programs-and-services/legacy-life",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-elizabeth-gutierrez",
    slug: "elizabeth-gutierrez",
    patient_name: "Elizabeth Gutierrez",
    title: "Texas Mom Elizabeth Gutierrez Is Fighting for Her Third Kidney",
    medical_condition: "Kidney Failure (FSGS)",
    story_text: `🚨 A Young Mother Is Fighting for Her Third Kidney — Elizabeth Gutierrez Needs a Living Donor 💔💚

A young mother in Corpus Christi, Texas, is making an emotional plea to strangers, hoping that one person will step forward and help give her another chance at life.

Elizabeth Gutierrez, 33, has already endured two kidney transplants. Now, after years of battling kidney disease, she needs a third — and this time, she is hoping for a living donor.

💔 A 33-YEAR-OLD MOTHER FACING ANOTHER FIGHT

• 🩺 Elizabeth was just 16 when doctors discovered that her kidneys were scarred and severely damaged.

• 🧬 She was diagnosed with FSGS, a kidney disorder that can cause progressive loss of kidney function.

• 🏥 Her first two kidney transplants came from deceased donors.

• ⏰ She currently spends about three hours on dialysis, three days every week.

• 🏥 Last month, she endured a seven-day hospital stay that left her exhausted and frightened.

🚗 HER FATHER’S MESSAGE TOOK TO THE ROAD

After Elizabeth’s difficult hospitalization, her father placed a simple but powerful message on the family car: “We are seeking a HERO to donate a kidney to my 33yr. old daughter.”

The photo was shared on Facebook, and calls began coming in from people interested in becoming potential donors. Elizabeth says she is deeply grateful to people willing to consider helping someone they don’t even know.

👧 HER DAUGHTER IS HER GREATEST MOTIVATION

For Elizabeth, this fight is about her young daughter. ❤️ She wants to be there to watch her grow up.

🩺 HOW TO EXPLORE KIDNEY DONATION FOR ELIZABETH

🏥 Methodist Transplant Institute — Living Kidney Donor Patient Care Center (San Antonio)

📞 Living Donor Hotline: 210-575-4483

📞 Toll-free: 1-800-888-0402

🌐 Methodist Healthcare Kidney Live Donor Program: https://www.sahealth.com/patient-resources/kidney-live-donor-program

👉 Tell the transplant team you are interested in being evaluated as a potential living donor for Elizabeth Gutierrez. They can also explain paired kidney donation and blood-type-incompatible options.

📱 Family contact shown on the public appeal: 361-696-5405

Her doctors and transplant team — not the public — will determine donor eligibility and compatibility through medical evaluation.

🤝 CAN’T DONATE? YOU CAN STILL HELP

Share Elizabeth’s story with your friends and community, forward it to someone who may be interested in living donation, and keep Elizabeth and her daughter in your thoughts and prayers.

💚 #KidneyForElizabeth #LivingKidneyDonor #DonateLife #BeTheHero`,
    image_url: null as string | null,
    contact_phone: "210-575-4483",
    social_other: "https://www.sahealth.com/patient-resources/kidney-live-donor-program",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-hailey-simms",
    slug: "hailey-simms",
    patient_name: "Hailey Simms",
    title: "20-Year-Old Hailey Simms Needs an O-Negative Living Kidney Donor",
    medical_condition: "Stage 5 Kidney Failure",
    story_text: `🚨 20-Year-Old Hailey Simms Faces Stage 5 Kidney Failure — One O-Negative Donor Could Change Everything 💚🩺

At just 20 years old, Hailey Simms of Medford, Oregon, is facing an extraordinary medical battle. Hailey was diagnosed with Stage 5 kidney failure in February 2025 and is now urgently searching for a living kidney donor with O-negative blood type.

• 💚 Her appeal is specifically seeking a living donor with O-negative blood type.

• 🙏 Potential donors from the Rogue Valley and beyond are encouraged to learn more through OHSU’s living-donor program.

🩺 HOW YOU CAN HELP HAILEY

If you are healthy, have O-negative blood, and want to explore living kidney donation, start at the OHSU Living Donor Program: https://ohsulivingdonor.org/

❤️ To identify Hailey as the intended recipient in the application: legal name Hailey Burlington, date of birth January 22, 2006.

🏥 OHSU Clinical Transplant Services — Living Kidney Donation

📞 503-494-8500

📧 livingdonation@ohsu.edu

👉 When contacting OHSU, tell them you are interested in living kidney donation for Hailey Burlington.

⚠️ Blood type and initial health information do not by themselves determine whether someone can donate. OHSU conducts an independent medical evaluation, and donors can withdraw at any time before surgery.

💚 YOU DON’T HAVE TO KNOW HAILEY TO EXPLORE DONATION

A living donor does not have to be a family member. OHSU also offers paired-exchange options when a donor and recipient are not compatible.

🤝 CAN’T DONATE? YOU CAN STILL HELP

Share Hailey’s story, tell friends and family about the search for an O-negative living donor, and forward it to people in the Rogue Valley and beyond.

💚 The person who could help her may be reading this today.

#KidneyForHailey #LivingDonorNeeded #DonateLife`,
    image_url: "https://saveoneperson.org/wp-content/uploads/2026/08/hailey.jpg" as string | null,
    contact_phone: "503-494-8500",
    contact_email: "livingdonation@ohsu.edu",
    social_other: "https://ohsulivingdonor.org/",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-captain-dj-pavasaris",
    slug: "captain-dj-pavasaris",
    patient_name: "Captain DJ Pavasaris",
    title: "A Fire Captain Who Spent 13 Years Saving Lives Now Needs One Hero to Save His",
    medical_condition: "Advanced Kidney Disease",
    story_text: `🚒💚 For more than a decade, Captain Donald J. “DJ” Pavasaris answered emergency calls without hesitation, risking his own safety to protect the residents of Berlin, Connecticut.

Today, the man who has spent 13 years serving his community through Kensington Fire-Rescue is facing the toughest battle of his life — not against flames, but against kidney disease.

💚 CAPTAIN DJ NEEDS A LIVING KIDNEY DONOR.

Known as a devoted husband, family man, mentor and trusted firefighter, DJ has spent countless hours protecting complete strangers during their darkest moments. Today, he is battling advanced kidney disease and urgently needs a life-saving kidney transplant.

⏳ TIME IS PRECIOUS

According to Kensington Fire-Rescue, patients on the deceased-donor waiting list often wait 5 to 7 years for a compatible kidney. A living kidney donor could reduce that wait to just a few months — and a donor does not need to be related to DJ to be considered.

❤️ A COMMUNITY IS RALLYING BEHIND ONE OF ITS OWN

His fellow firefighters describe him as a devoted family man, a respected fire captain, a loyal friend, and someone who has always answered the call whenever others needed help. Now, they are asking the public to answer one call for him.

🩺 HOW TO EXPLORE DONATION FOR CAPTAIN DJ

🏥 Hartford Hospital — Living Kidney Donation Program

📞 Living Donor Coordinator: 860-696-2021

🌐 https://hartfordhospital.org/services/transplant/living-kidney-donation

👉 Tell the transplant team you are interested in being evaluated as a living kidney donor for Captain Donald J. “DJ” Pavasaris. Even if you are not a direct match, they can explain whether paired kidney donation may help.

🤝 NOT ABLE TO DONATE? YOU CAN STILL SAVE A LIFE

Share DJ’s story with your family, friends and coworkers. One share could reach the person who becomes DJ’s lifesaving donor.

For years, Captain DJ rushed toward danger to protect his neighbors without asking for anything in return. Today, he’s simply hoping that one compassionate person will step forward.

💚 The hero who can save Captain DJ’s life may be reading this today.

#KidneyForDJ #FirefighterStrong #LivingDonorNeeded #BeTheHero`,
    image_url: "https://saveoneperson.org/wp-content/uploads/2026/07/HEROCT.jpg" as string | null,
    contact_phone: "860-696-2021",
    social_other: "https://hartfordhospital.org/services/transplant/living-kidney-donation",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-tristan-allen",
    slug: "tristan-allen",
    patient_name: "Tristan Allen",
    title: "19-Month-Old Tristan Allen Needs a Kidney: Clovis Family’s Urgent Plea",
    medical_condition: "End-Stage Renal Disease",
    story_text: `🚨 A Toddler’s Life Depends on One Miracle 💔🩺

A heartbreaking story out of Clovis, California is touching hearts across the community and beyond.

At just 19 months old, Tristan Allen should be discovering the world, taking tiny steps, and filling his family’s home with laughter. Instead, this little boy is fighting for his life.

Born with end-stage renal disease, Tristan urgently needs a life-saving kidney transplant — and his family is making an emotional public appeal in hopes of finding a living donor.

• 🩺 Tristan was born with end-stage renal disease.

• 💔 His family has faced constant medical uncertainty from the very beginning.

• ⏳ A kidney transplant is now critical for his long-term survival.

• 🌟 A successful transplant could give him the chance to grow, play and simply be a child.

🩺 HOW TO EXPLORE DONATION

🏥 UCSF Living Kidney Donor Program: https://www.ucsfhealth.org/programs/living-kidney-donor-transplant

📞 UCSF Living Donor Program: (415) 353-1888

👉 Mention your interest in living kidney donation and ask about evaluation options.

💚 Support Team Tristan through COTA (Children’s Organ Transplant Association): https://cota.org/

🤝 NOT A DONOR? YOU CAN STILL HELP

Share Tristan’s story widely and talk about living organ donation. One share could reach the right person.

Somewhere, there may be a person who can change Tristan’s future — and that person may be reading this today.

#KidneyForTristan #LivingDonorNeeded #DonateLife`,
    image_url: "https://saveoneperson.org/wp-content/uploads/2026/06/TRISTANBABY.jpg" as string | null,
    contact_phone: "(415) 353-1888",
    social_other: "https://www.ucsfhealth.org/programs/living-kidney-donor-transplant",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: "featured-cleto-rodriguez",
    slug: "cleto-rodriguez",
    patient_name: "Cleto Rodriguez",
    title: "Comedian Cleto Rodriguez Needs a Living Kidney Donor",
    medical_condition: "Stage 5 Kidney Disease",
    story_text: `SAVE ONE ALERT — ONE PERSON. ONE ORGAN. ONE LIFE.

San Antonio comedian and TV personality Cleto Rodriguez has been diagnosed with Stage Five Kidney Disease. His kidney function is at only 10%.

Doctors also discovered two serious heart blockages, one at 95% and another at 92%.

Cleto is now on dialysis several times a week while waiting for the right kidney donor match. A living kidney donor could help save his life.

“God’s got more for me to do. More people to make laugh.”

YOU CAN BE THE REASON HE GETS TO SEE TOMORROW.

Living kidney donation is safe. Donors can live a healthy life with one kidney.

TO HELP OR GET TESTED

National Kidney Registry — kidneyregistry.com. This is the recommended way to begin the living donor evaluation process.

Thank you for helping save a life. Please share this message.`,
    image_url: "https://saveoneperson.org/wp-content/uploads/2026/05/image.png" as string | null,
    social_other: "https://www.kidneyregistry.com",
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: "open",
  },
  {
    id: 'featured-brittany-hood',
    slug: 'brittany-hood',
    patient_name: 'Brittany Hood',
    title: 'She Has Spent Years Showing Up for Her Students. Now Brittany Needs a Living Kidney Donor',
    medical_condition: 'Polycystic Kidney Disease',
    story_text: `Every day, Brittany Hood puts on her uniform, walks into school and shows up for the children who depend on her. She's a 35-year-old school resource officer at Ronald McNair Junior High School in Lake City, South Carolina, and she also coaches three sports at Lake City High School. She has built her life around serving others.

Now, Brittany is the one asking for help. 💔 She needs a kidney transplant.

Brittany has polycystic kidney disease (PKD), a genetic condition that has progressively damaged her kidneys. Her kidney function has now declined to the point that she needs a transplant, and she has recently been placed on the kidney-transplant waiting list.

🩺 HER SEARCH FOR A DONOR IS NOW URGENT

Brittany was diagnosed with PKD about four years ago. At first, the disease barely interfered with her life. “I just lived a normal life.” She continued rebuilding her career in law enforcement, returned to her community and kept doing what she loves.

But the disease has progressed. Today, she is waiting for a kidney while continuing to work, coach and serve the young people in her community.

❤️ WHY A LIVING DONOR MATTERS

Because Brittany is only 35, her doctors are encouraging her to pursue a living kidney donor. Brittany explained that doctors prefer a living donor because a kidney from a living donor can potentially provide a longer-lasting transplant than a deceased-donor kidney.

Several people have already reached out and completed an initial donor survey. But Brittany is still waiting for an answer.

👩‍🏫 SHE SHOWS UP FOR HER STUDENTS — EVEN ON THE HARD DAYS

Brittany says some days are physically and emotionally difficult. But then she thinks about the children. The students are counting on her. So she comes to work with a smile. She talks with them. She coaches. She keeps going.

“The kids need you. So, I always come with a smile on my face.”

That determination is what makes her story so powerful.

🙏 NOW SHE NEEDS SOMEONE TO SHOW UP FOR HER

Brittany isn't asking for money. She's searching for something far more precious: 🩷 a potential living kidney donor.

If you are interested in exploring living kidney donation, the transplant team—not the recipient or her family—will determine whether you are medically eligible.

🏥 INTERESTED IN LEARNING ABOUT LIVING KIDNEY DONATION?

Potential donors should contact a transplant center directly and request a living-donor evaluation.

MUSC Health — Living Donor Program: 📞 843-792-5097

MUSC Health Kidney Transplant Program: ☎️ 800-277-8687

📍 MUSC Health Transplant Clinic, 135 Rutledge Avenue, Charleston, SC 29425

MUSC Health confirms that potential living donors are screened and evaluated by the transplant team.

⚠️ Please do not assume that you are medically eligible—or ineligible—to donate. A transplant center must perform the appropriate confidential evaluation.

📢 CAN'T DONATE? YOU CAN STILL HELP!

You don't have to be Brittany's donor to make a difference. 📲 Share her story. 👥 Tell your friends and family. 📱 Share it on social media.

The person who can help Brittany may be someone you've never met. Someone who simply hasn't heard her story yet.

💚 SHE HAS SPENT YEARS SERVING OTHERS. Now let's help her find someone willing to stand beside her.

Brittany continues to put one foot in front of the other—with faith, family, students and her community keeping her going. She remains hopeful that the right donor will come along.

“If it's God's time, God's going to always provide.”

🙏 Please share Brittany Hood's story. 💚 One person. One kidney. One extraordinary opportunity to change a life. Someone out there may be the person Brittany is waiting for.

#KidneyForBrittany #HelpBrittany #LivingKidneyDonor #DonateLife #PKD`,
    image_url: '/images/urgent/brittany-hood.jpg',
    contact_phone: '843-792-5097',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-john-jj-gillen',
    slug: 'john-jj-gillen',
    patient_name: 'John “JJ” Gillen',
    title: 'After 40+ Years of Saving Others, Former Wantagh Fire Chief JJ Gillen Needs a Kidney Hero',
    medical_condition: 'Kidney Failure (Type O)',
    story_text: `For more than 40 years, John “JJ” Gillen devoted himself to protecting and serving his community. He served as a longtime Wantagh volunteer firefighter, rising to positions including chief and commissioner, while also spending decades with the NYPD, eventually retiring as a sergeant and commanding officer of the 110th Precinct.

Now, the man who spent his life answering calls for help is facing an emergency of his own. JJ urgently needs a living kidney donor, and his family is hoping that sharing his story will help find the person who can give him a second chance.

A hero who now needs a hero: JJ spent more than four decades volunteering with the Wantagh Fire Department. He joined the NYPD in 1982, served in Queens, and rose to sergeant and commanding officer. He and his wife, Karen, have been married for 44 years and raised two daughters, and today JJ is a grandfather to three granddaughters and one grandson.

Following a quadruple bypass last November, his kidney function initially appeared to improve but later deteriorated. Recent family updates put his kidney function at approximately 15%, and his family says dialysis would become necessary if it falls to around 10%. The family is now urgently searching for a living Type-O kidney donor.

“It's his turn for somebody to help him.” JJ's family says helping others has always been part of who he is. Now, after decades of serving his community, his loved ones are asking the community to stand behind him.

How to explore living kidney donation for JJ: if you are a healthy adult and want to learn whether you could become a living kidney donor for John “JJ” Gillen, contact the NYU Langone Health Living Kidney Donor Program. Call the living donor team at 212-263-3621 or email NYUTrLivingDonor@NYULangone.org, and explain that you are interested in being evaluated as a potential living donor for John “JJ” Gillen.

Potential donors undergo a confidential medical evaluation. You don't have to be a family member: healthy people can donate to relatives, friends, coworkers, or even strangers, and paired kidney exchange can provide another option when a donor and recipient aren't directly compatible.

Can't donate? You can still help. Share JJ's story with friends, family, coworkers, and community groups. The right donor could be someone outside JJ's immediate circle. #KidneyForJJ

For more than four decades, JJ Gillen answered the call when other people needed help. Now the call is for him.`,
    image_url: '/images/urgent/jj-gillen.jpg',
    contact_email: 'NYUTrLivingDonor@NYULangone.org',
    contact_phone: '212-263-3621',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
  {
    id: 'featured-jeffrey-sorrell',
    slug: 'jeffrey-sorrell',
    patient_name: 'Jeffrey Sorrell',
    title: 'Jeffrey Sorrell Desperately Needs a Living Kidney Donor',
    medical_condition: 'Kidney Disease',
    story_text: `Jeffrey (Jeff) Sorrell is a devoted son, brother, uncle, and loyal friend. He works at Dana-Farber Cancer Institute in a research lab focused on multiple myeloma. That is also where he met his girlfriend, who is originally from Tokyo, Japan, and is his biggest champion.

Jeff loves music. He plays guitar and likes tinkering with equipment. He is happiest with his close-knit family and friends, cheering on Boston sports teams, and relaxing on Cape Cod. He has always been a proud super-fan of his nephews, often seen at their games as they grew up.

Jeff Sorrell is a childhood cancer survivor, and his kidney disease began about 18 years ago, possibly linked to his cancer treatment. In 2015, after two years on dialysis, he received a kidney through the National Kidney Registry. His sister donated her kidney so he could receive one, and they became part of the longest kidney chain in history: 35 donor-recipient pairs.

That kidney gave Jeff nine good years. Two years ago it began to fail, and he is back on dialysis three days a week, starting before sunrise, while still going to work. No family member or friend tested so far is a match, and Jeff is considered hard to match.

You do not have to be a match to help. Through the National Kidney Registry, you can donate on Jeff Sorrell's behalf and he receives a compatible kidney through a paired exchange. Testing, surgery and hospital costs are covered, and donors can live anywhere in the U.S. To learn more or to get tested, please visit nkr.org/WAF939. Even sharing Jeff's story helps.

No one should die because their story wasn't told.`,
    image_url: '/images/urgent/jeffrey.jpg',
    social_other: 'https://nkr.org/WAF939',
    donation_goal: null,
    donation_raised: 0,
    urgent: true,
    published: true,
    status: 'open',
  },
]

export function getFeaturedRequest(slug: string) {
  return FEATURED_REQUESTS.find((r) => r.slug === slug) ?? null
}
