# Redirects — Tulsa Water Damage Repair (Astro rebuild)

User order 2026-12-07. This OVERRIDES the old no-redirects rule, but ONLY for
these 11 URLs. No other redirect exists anywhere in this project.

## Rule

- The 14 INDEXED pages keep their EXACT old URLs (no change, no redirect).
- The 11 UNINDEXED services move to direct root URLs (no `/services/` prefix).
- Each old URL 301-redirects to its new URL.
- Areas keep `/service-areas/`, resources keep `/resources/`.

## The 11 redirects (all 301)

| # | Old URL (redirect source) | New URL (destination) |
|---|---|---|
| 1 | /services/ac-drain-line-overflow-cleanup | /ac-drain-line-overflow-cleanup |
| 2 | /services/appliance-leak-water-damage | /appliance-leak-water-damage |
| 3 | /services/burst-pipe-water-damage | /burst-pipe-water-damage |
| 4 | /services/ceiling-water-damage | /ceiling-water-damage |
| 5 | /services/flooded-basement-cleanup | /flooded-basement-cleanup |
| 6 | /services/hardwood-floor-drying | /hardwood-floor-drying |
| 7 | /services/roof-leak-water-damage | /roof-leak-water-damage |
| 8 | /services/sewage-backup-cleanup | /sewage-backup-cleanup |
| 9 | /services/slab-leak-water-damage | /slab-leak-water-damage |
| 10 | /services/smoke-soot-damage-cleanup | /smoke-soot-damage-cleanup |
| 11 | /services/water-heater-leak-cleanup | /water-heater-leak-cleanup |

## Implementation

- `astro.config.mjs` — `redirects` map (the Astro-native record; 301s).
- `vercel.json` — the same 11 redirects (the edge mechanism that makes them
  true HTTP 301s on Vercel static hosting; Astro static output on its own
  emits meta-refresh pages, not true 301s — verified at build time).

## The 14 indexed pages (UNCHANGED — no redirect)

`/`, `/services`, `/about-us`, `/commercial`, `/contact`,
`/services/emergency-water-damage-restoration`, `/services/fire-damage-restoration`,
`/services/storm-damage-repair`, `/services/flood-damage-restoration`,
`/services/commercial-water-damage`, `/services/water-mitigation`,
`/services/mold-remediation`, `/resources/how-long-does-water-damage-take-to-dry`,
`/resources/mold-after-water-damage-tulsa`.
