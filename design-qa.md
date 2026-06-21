# Design QA — 黄师傅的《科学与人文》

- **source visual truth path:** `/private/tmp/edward-home-desktop.png` (the previously approved paper-and-serif homepage direction)
- **implementation screenshot path:** `/private/tmp/edward-rebuild-home.png`
- **mobile screenshot path:** `/private/tmp/edward-rebuild-mobile-v5.png`
- **comparison evidence:** `/private/tmp/edward-design-compare.png` (source and implementation, desktop 1440px wide)
- **viewport:** desktop 1440 × 1200; mobile 390 × 1000
- **state:** homepage at initial scroll position; notes page at the default “精选” filter

## 2026-06-21 visual refinement and content check

- **updated desktop review:** `/private/tmp/edward-courses-full.png` and `/private/tmp/edward-journeys-full.png`
- **updated mobile review:** `/private/tmp/edward-journeys-mobile.png` (390px wide)
- **scope:** standardized media framing, selected teacher portraits, journey imagery, and the Life Philosophy class section.

### Verification

- All nine public pages were checked at desktop and mobile widths: no horizontal overflow and no broken images.
- Editorial cards resolve to a consistent 4:3 media frame; feature and hero images use a consistent cover crop rather than relying on each source image's natural dimensions.
- The new course portraits and teacher descriptions are paired from the supplied `思想食堂讲师介绍.pptx`; the Life Philosophy class image and journey hero are selected from the supplied journey materials.
- The paper / ink / pine system and Songti display hierarchy remain the visual through-line. The added teacher section uses restrained borders, real portraits, and a sober information hierarchy.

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
