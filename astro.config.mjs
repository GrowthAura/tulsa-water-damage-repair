// @ts-check
import { defineConfig } from 'astro/config';

// Tulsa Water Damage Repair — Astro rebuild (static output).
// URL PLAN (user order 2026-12-07): the 14 indexed pages keep their exact
// old URLs; the 11 unindexed services move to direct root URLs with a 301
// from each old /services/<slug> URL. Areas keep /service-areas/, resources
// keep /resources/. This overrides the old no-redirects rule, ONLY for
// these 11 redirects, plus /commercial -> /services/commercial-water-damage
// (light-polish docx 2026-12-14). No other redirect exists in this project.
export default defineConfig({
  site: 'https://www.tulsawaterdamagerepair.com',
  output: 'static',
  // Flat .html files (services.html, not services/index.html) — matches the
  // live site's no-slash URL form. (trailingSlash alone does not change the
  // file layout; build.format does.)
  build: { format: 'file' },
  // All pages no-slash, homepage "/" only — matches the live site's URL form.
  trailingSlash: 'never',
  redirects: {
    '/services/ac-drain-line-overflow-cleanup': { status: 301, destination: '/ac-drain-line-overflow-cleanup' },
    '/services/appliance-leak-water-damage': { status: 301, destination: '/appliance-leak-water-damage' },
    '/services/burst-pipe-water-damage': { status: 301, destination: '/burst-pipe-water-damage' },
    '/services/ceiling-water-damage': { status: 301, destination: '/ceiling-water-damage' },
    '/services/flooded-basement-cleanup': { status: 301, destination: '/flooded-basement-cleanup' },
    '/services/hardwood-floor-drying': { status: 301, destination: '/hardwood-floor-drying' },
    '/services/roof-leak-water-damage': { status: 301, destination: '/roof-leak-water-damage' },
    '/services/sewage-backup-cleanup': { status: 301, destination: '/sewage-backup-cleanup' },
    '/services/slab-leak-water-damage': { status: 301, destination: '/slab-leak-water-damage' },
    '/services/smoke-soot-damage-cleanup': { status: 301, destination: '/smoke-soot-damage-cleanup' },
    '/services/water-heater-leak-cleanup': { status: 301, destination: '/water-heater-leak-cleanup' },
    '/commercial': { status: 301, destination: '/services/commercial-water-damage' },
  },
});
