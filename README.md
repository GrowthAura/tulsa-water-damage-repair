# Tulsa Hardwood New Site (local only)

Brand-new site started 2026-12-23. Previous website forgotten per owner order; nothing here is copied from the old project. Local only until owner word + token.

## Pages built
1. `/` Homepage, Hardwood Floor Water Damage Tulsa (content/01-homepage.md)
2. `/hardwood-floor-drying` (content/02-hardwood-floor-drying.md)

More pages only as owner sends them. Links to unsent pages stay plain text.

## Theme
Outside inspiration studied 2026-12-23:
- Wildcore Studio restoration design guide: call button always reachable, real crew/truck photos, calm emergency-first order.
- BOOSTD restoration designs (Harrow: plaster and walnut; Tidewater: tide and sand): warm plaster base, walnut tones, serif display type.
- Digital Roots Media restoration design: emergency calling first, real job photos, plain insurance wording.

Chosen identity: warm plaster (#faf5ec) + deep ink navy (#14263b) + walnut (#54331f) + copper (#b45a28), Newsreader serif headings + Archivo body, self-hosted fonts. Not the old Everett green/mint, no black/yellow.

## Facts
- Phone (918) 395-9320, address 400 S 129th E Ave, Tulsa, OK 74108 (previous address, owner order).
- Canonicals exactly as pasted (apex).
- Images: real YouTube frames, sources in qa/images/SOURCES.md; branded van carries Tulsa Water Damage Repair + (918) 395-9320.

## Commands
- `python3 scripts/parse_content.py` regenerates src/data/pages.json from content pastes.
- `npm run build` builds dist/ (2 pages).
- `python3 scripts/verify.py` word-diff + schema/link checks.
- `python3 scripts/screenshots.py` desktop/mobile screenshots to qa/screenshots/.
