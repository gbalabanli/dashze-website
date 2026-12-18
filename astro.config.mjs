// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Static output for GitHub Pages behind Cloudflare DNS (https://dashze.com).
// No SSR adapter, no client framework. Every page is pre-rendered HTML.
export default defineConfig({
  site: 'https://dashze.com',
  base: '/',
  output: 'static',
  trailingSlash: 'always',
  compressHTML: false,
  integrations: [
    // Legacy legal redirects are noindex; keep them out of the sitemap.
    sitemap({ filter: (page) => !page.includes('/milelog-ai/') }),
  ],
});
