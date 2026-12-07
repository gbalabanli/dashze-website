const ROOT = import.meta.env.BASE_URL.replace(/\/$/, '');

/** Prefix a root-absolute path with the Astro base (currently ''). */
export function u(path: string): string {
  return `${ROOT}${path}`;
}

export const SITE = 'https://dashze.com';
export const SITE_NAME = 'Dashze';
export const STUDIO_NAME = 'Dashze Labs';
export const EMAIL = 'support@dashze.com';
export const LEGAL_NAME = 'Dashze Labs';
export const LOCATION = 'İstanbul, Türkiye';
export const ADDRESS = 'Aydınevler Mahallesi 32/3, 34854 İstanbul (Anadolu), Türkiye';
export const TAGLINE = 'Small apps. Serious craft.';
export const DESCRIPTION =
  'Dashze Labs is an independent app studio in İstanbul building focused mobile apps for work, play, and wellbeing. Local-first, ad-free, and made to last.';

export const NAV = [
  { href: '/apps/', label: 'Apps' },
  { href: '/#studio', label: 'Studio' },
  { href: '/privacy/', label: 'Privacy' },
  { href: '/support/', label: 'Support' },
];

export function absoluteUrl(path: string): string {
  return SITE + u(path);
}

export function currentYear(): number {
  return new Date().getFullYear();
}
