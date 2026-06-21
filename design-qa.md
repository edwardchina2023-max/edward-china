# Design QA — 黄师傅的《科学与人文》

- **source visual truth path:** `/private/tmp/edward-home-desktop.png` (the previously approved paper-and-serif homepage direction)
- **implementation screenshot path:** `/private/tmp/edward-rebuild-home.png`
- **mobile screenshot path:** `/private/tmp/edward-rebuild-mobile-v5.png`
- **comparison evidence:** `/private/tmp/edward-design-compare.png` (source and implementation, desktop 1440px wide)
- **viewport:** desktop 1440 × 1200; mobile 390 × 1000
- **state:** homepage at initial scroll position; notes page at the default “精选” filter

## Findings

No actionable P0, P1, or P2 findings remain.

- **Typography:** preserved the source’s Songti-led display hierarchy, small uppercase eyebrow treatment, and restrained sans-serif interface labels. Mobile hero type was reduced and rechecked so Chinese lines do not clip.
- **Spacing and layout rhythm:** preserved the original two-column desktop hero logic while expanding the archive introduction below it. Mobile changes to a single column with a reading-first title order.
- **Colors and tokens:** the paper, ink, coral, pine, and sky palette remains consistent across the new page system.
- **Image quality and asset fidelity:** all visible people are sourced from Huang Shifu’s provided photo archive; the previous family photo was removed. Activities, journeys, and video pages use supplied visual assets. No placeholder people or generated imagery are used.
- **Copy and content:** homepage now introduces the archive rather than acting as a one-page card; the 1071-note archive, course records, journey routes, video wall, timeline, and about page are reachable from the shared navigation.
- **Responsive interaction:** the desktop sticky dropdown navigation and mobile horizontal navigation were checked. The notes page successfully loaded its JSON dataset and displayed selected entries.

## Patches made since the previous QA pass

1. Replaced the family-photo entry image with an activity image.
2. Moved shared styles and behavior into `assets/css/` and `assets/js/`.
3. Added responsive mobile navigation and reduced the mobile display type scale to avoid clipping.
4. Added notes data extraction, filters, year navigation, and full-text expansion.

## Implementation checklist

- [x] Desktop homepage rendered with relative assets.
- [x] Mobile homepage rendered without heading overflow.
- [x] Notes data (`1071` entries, `76` featured) loaded from `notes/data.json`.
- [x] Local links and image references resolve to existing files.
- [x] No runtime image 404s observed (except the browser’s optional favicon request).

## Follow-up polish

- [P3] Individual video titles can be replaced when their final editorial headlines are provided; the current wall is intentionally presented as a dated visual index.

final result: passed
