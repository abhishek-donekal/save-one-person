import type { ShopProduct } from './types'

// Shorter, clearer names for products imported with sentence-style titles.
const RENAME: Record<string, string> = {
  'tax-deductible donation to save a life.': 'Donate to Save a Life',
  'protecting your assets and legacy.': 'Asset & Legacy Protection',
  'coverage for long-term medical care': 'Long-Term Care Coverage',
  'mark jenkins — celebrity trainer & health coach.': 'Training with Mark Jenkins',
  'sara yardeni — integrative healer': 'Healing with Sara Yardeni',
  'tasty gummies loaded with nutrients.': 'Nutrient Gummies',
  'daily nutrition from 30 fruits, veggies & omegas.': 'Daily Whole-Food Nutrition',
  'nutrition counseling with our expert rdn doctor.': 'Nutrition Counseling with an RDN',
  'theta healing: transform beliefs to heal fully.': 'Theta Healing Session',
  'publicize your life-saving need- find your miracle match': 'Publicize Your Need: Find Your Miracle Match',
  "is there a god? one woman's fast track to the divine: from despair to bliss without drugs": "Is There a God? One Woman's Fast Track to the Divine",
}

export const SECTIONS = ['Give', 'Wear & Gifts', 'Read', 'Healing & Wellness', 'Planning & Services'] as const
export type Section = (typeof SECTIONS)[number]

export function sectionOf(p: Pick<ShopProduct, 'title' | 'product_type' | 'tags'>): Section {
  const t = `${p.title} ${p.product_type || ''} ${(p.tags || []).join(' ')}`.toLowerCase()
  if (/donat/.test(t)) return 'Give'
  if (/apparel|t-shirt|tee\b/.test(t)) return 'Wear & Gifts'
  if (/counsel|nutrition|healing|theta/.test(t)) return 'Healing & Wellness'
  if (/\bbook\b|brochure|guide|save me, save the world|is there a god/.test(t)) return 'Read'
  if (/publiciz|asset|legacy|long-term care|coverage|insurance/.test(t)) return 'Planning & Services'
  return 'Healing & Wellness'
}

export function renameTitle(title: string): string {
  return RENAME[title.trim().toLowerCase()] ?? title
}

/** Products taken off the site entirely (not listed, and their page 404s). */
// "Save Me, Save the World: A Guide to Becoming a Superhero"
// "A Year Journey of Growth, Learning and Health" ($19,995) — removed Nov 26, 2026 (Lauren)
// "Publicize Your Need: Find Your Miracle Match" ($499 membership) — removed Nov 26, 2026 (Lauren)
const REMOVED_HANDLES = [
  'save-me-save-the-world',
  'a-year-journey-of-growth-learning-and-health',
  'one-membership',
  // Free items that bring no money to Save One Person — removed Nov 26, 2026 (Lauren)
  'estate-planning',
  'long-term-health-insurance',
  'ann-wigmore-health-institute-discount-code',
]

/**
 * Wellness products and services moved off saveonepersonnow.org to goblessyourself.org
 * (Nov 30, 2026, Lauren) so the nonprofit site meets Google Ad Grants' commercial-activity
 * rule. They stay in Shopify and are sold from the Go Bless Yourself page.
 */
export const WELLNESS_HANDLES = [
  'organic-makeup',
  'organic-anti-aging-supplements',
  'wellness-weight-loss-perfect-together-embracing-balanced-portions-healthy-habits-nutrition',
  'mark-jenkins',
  'sara-yardeni',
  'nutritious-and-delicious-gummies',
  'experience-the-power-of-30-fruits-veggies-and-omegas-your-daily-boost-in-four-easy-bottles',
  'nutrition-counseling-with-our-in-house-rdn-doctor',
  'theta-healing-30-minute-session',
]

export function isRemoved(p: Pick<ShopProduct, 'title' | 'handle'>): boolean {
  return REMOVED_HANDLES.includes(p.handle) || WELLNESS_HANDLES.includes(p.handle) || /superhero|publiciz|year journey/i.test(p.title)
}

/** Books get their whole cover shown instead of a cropped square. */
export function isBook(p: Pick<ShopProduct, 'title' | 'product_type' | 'tags'>): boolean {
  return sectionOf(p) === 'Read'
}

/** Very high-priced programs stay reachable by link but are kept off the main shop list. */
export function hiddenFromList(p: ShopProduct): boolean {
  return p.variants.length > 0 && p.variants.every((v) => v.price >= 10000)
}
