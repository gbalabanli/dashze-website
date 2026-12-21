export type Category = 'business' | 'games' | 'fitness';
export type AppStatus = 'live' | 'soon' | 'concept';

export interface AppEntry {
  slug: string;
  name: string;
  subtitle?: string;
  category: Category;
  categoryLabel: string;
  status: AppStatus;
  statusLabel: string;
  statusShort: string;
  tagline: string;
  description: string;
  icon?: string;
  monogram?: string;
  accent: string;
  accentSoft: string;
  chips: string[];
  href?: string;
  storeUrl?: string;
  externalUrl?: string;
  externalLabel?: string;
  privacyHref?: string;
  termsHref?: string;
  featured?: boolean;
}

export interface CategoryEntry {
  slug: Category;
  label: string;
  title: string;
  blurb: string;
  meta: string;
  accent: string;
  accentSoft: string;
}

export const CATEGORIES: CategoryEntry[] = [
  {
    slug: 'business',
    label: 'Business',
    title: 'Business solutions',
    blurb: 'Mileage logs, invoices, and client work — small tools that remove busywork instead of adding it.',
    meta: '2 coming soon · 2 concepts',
    accent: 'var(--blue)',
    accentSoft: 'var(--blue-soft)',
  },
  {
    slug: 'games',
    label: 'Games',
    title: 'Games',
    blurb: 'Quick breaks that work without a signal. Offline-first games are in the workshop.',
    meta: '1 concept',
    accent: 'var(--orange)',
    accentSoft: 'var(--orange-soft)',
  },
  {
    slug: 'fitness',
    label: 'Fitness',
    title: 'Fitness & wellbeing',
    blurb: 'Movement that fits the day. Posture Plus turns a few quiet minutes into a repeatable mobility habit.',
    meta: '1 coming soon',
    accent: 'var(--mint)',
    accentSoft: 'var(--mint-soft)',
  },
];

export const APPS: AppEntry[] = [
  {
    slug: 'posture-plus',
    name: 'Posture Plus',
    category: 'fitness',
    categoryLabel: 'Fitness',
    status: 'soon',
    statusLabel: 'Coming soon to Google Play',
    statusShort: 'Coming soon',
    tagline: 'Daily posture and mobility routines for a straighter, more comfortable back.',
    description:
      'Short, guided routines for desk days. Eight programs, 33 exercises, and progress that never leaves your phone.',
    icon: '/apps/posture-plus/icon.png',
    accent: 'var(--mint)',
    accentSoft: 'var(--mint-soft)',
    chips: ['8 programs', '33 exercises', '5–25 min', 'English + Türkçe'],
    href: '/apps/posture-plus/',
    privacyHref: '/privacy/posture-plus/',
    featured: true,
  },
  {
    slug: 'milesaver',
    name: 'MileSaver',
    category: 'business',
    categoryLabel: 'Business',
    status: 'soon',
    statusLabel: 'Coming soon to Google Play',
    statusShort: 'Coming soon',
    tagline: 'Business mileage log and IRS tax deduction tracker — manual, local-first, and ready for your tax preparer.',
    description:
      'Log drives manually by title and distance in kilometers (saved in miles), classify Business or Personal with a required purpose, and export range-scoped PDF Audit Log and CSV records at the 2026 IRS business mileage rate — all on your device.',
    icon: '/apps/milesaver/icon.png',
    accent: 'var(--blue)',
    accentSoft: 'var(--blue-soft)',
    chips: ['Manual logging', 'Business + Personal', 'PDF + CSV', 'On-device data'],
    href: '/apps/milesaver/',
    privacyHref: '/privacy/milesaver/',
    termsHref: '/terms/milesaver/',
  },
  {
    slug: 'simple-invoice-maker',
    name: 'Billing & Simple Invoice Maker',
    subtitle: 'Proforma Invoice Maker on Google Play',
    category: 'business',
    categoryLabel: 'Business',
    status: 'soon',
    statusLabel: 'Coming soon to Google Play',
    statusShort: 'Coming soon',
    tagline: 'Fast PDF proforma invoices, quotes, and receipts — offline, with automatic tax totals and sequential numbers.',
    description:
      'Create a clean PDF document in seconds from your client, line items, and business profile. Five regional layouts (Canada default, US, UK, Germany, France) with local tax labels, tax IDs, payment details, and Letter or A4 paper — all calculated in CAD, USD, GBP, or EUR on your device.',
    icon: '/apps/simple-invoice-maker/icon.png',
    accent: 'var(--blue)',
    accentSoft: 'var(--blue-soft)',
    chips: ['PDF invoices', '5 regions', '4 currencies', 'Offline'],
    href: '/apps/simple-invoice-maker/',
    privacyHref: '/privacy/simple-invoice-maker/',
  },
  {
    slug: 'ledgerly',
    name: 'Ledgerly',
    category: 'business',
    categoryLabel: 'Business',
    status: 'concept',
    statusLabel: 'Concept',
    statusShort: 'Concept',
    tagline: 'Invoices, expenses, and the paperwork in between.',
    description:
      'A working idea for a small-business admin app that keeps the monthly close calm.',
    monogram: 'L',
    accent: 'var(--blue)',
    accentSoft: 'var(--blue-soft)',
    chips: ['Invoicing', 'Expenses'],
  },
  {
    slug: 'deskflow',
    name: 'Deskflow',
    category: 'business',
    categoryLabel: 'Business',
    status: 'concept',
    statusLabel: 'Concept',
    statusShort: 'Concept',
    tagline: 'A calm task board for small teams.',
    description:
      'A working idea for shared tasks, handoffs, and client work without another noisy workspace.',
    monogram: 'D',
    accent: 'var(--blue)',
    accentSoft: 'var(--blue-soft)',
    chips: ['Tasks', 'Teams'],
  },
  {
    slug: 'movedaily',
    name: 'MoveDaily',
    category: 'fitness',
    categoryLabel: 'Fitness',
    status: 'concept',
    statusLabel: 'Concept',
    statusShort: 'Concept',
    tagline: 'Two-minute mobility breaks for desk days.',
    description:
      'A working idea for gentle movement reminders that fit between meetings, not around them.',
    monogram: 'M',
    accent: 'var(--mint)',
    accentSoft: 'var(--mint-soft)',
    chips: ['Mobility', 'Habits'],
  },
  {
    slug: 'pocket-arcade',
    name: 'Pocket Arcade',
    category: 'games',
    categoryLabel: 'Games',
    status: 'concept',
    statusLabel: 'Concept',
    statusShort: 'Concept',
    tagline: 'Quick offline rounds for a two-minute break.',
    description:
      'A working idea for a small set of one-thumb games that open instantly and never need a connection.',
    monogram: 'A',
    accent: 'var(--orange)',
    accentSoft: 'var(--orange-soft)',
    chips: ['Offline', 'Quick rounds'],
  },
];

export function appsByCategory(category: Category): AppEntry[] {
  return APPS.filter((app) => app.category === category);
}

export function appBySlug(slug: string): AppEntry | undefined {
  return APPS.find((app) => app.slug === slug);
}

export function realApps(): AppEntry[] {
  return APPS.filter((app) => app.status !== 'concept');
}
