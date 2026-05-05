# Word Count Report: https://www.transtrack.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,122
- **env_word_count:** 17
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://transtrack.co/en](https://transtrack.co/en)

## Sources cited (pages crawled)

1. [https://transtrack.co/en](https://transtrack.co/en) — `en`, 1,084 tokens, 6 env hits — keywords: `water`×2, `environmental`×1, `sustainability`×1, `environments`×1, `solar`×1
2. [https://transtrack.co/en/solution/truck-appointment-system](https://transtrack.co/en/solution/truck-appointment-system) — `en`, 1,455 tokens, 1 env hits — keywords: `energy`×1
3. [https://transtrack.co/en/solution/vessel-monitoring-system](https://transtrack.co/en/solution/vessel-monitoring-system) — `en`, 1,151 tokens, 3 env hits — keywords: `waste`×2, `energy`×1
4. [https://transtrack.co/en/solution/vehice-maintenance-system](https://transtrack.co/en/solution/vehice-maintenance-system) — `?`, 0 tokens, 0 env hits
5. [https://transtrack.co/en/solution/vehicle-maintenance-system](https://transtrack.co/en/solution/vehicle-maintenance-system) — `en`, 1,065 tokens, 2 env hits — keywords: `waste`×1, `energy`×1
6. [https://transtrack.co/en/solution/port-transportation-system](https://transtrack.co/en/solution/port-transportation-system) — `?`, 0 tokens, 0 env hits
7. [https://transtrack.co/en/solution/electronic-seal](https://transtrack.co/en/solution/electronic-seal) — `en`, 669 tokens, 0 env hits
8. [https://transtrack.co/en/solution/port-transport-system](https://transtrack.co/en/solution/port-transport-system) — `en`, 527 tokens, 0 env hits
9. [https://transtrack.co/en/solution/mirroring-service](https://transtrack.co/en/solution/mirroring-service) — `en`, 917 tokens, 0 env hits
10. [https://transtrack.co/en/solution/order-planning-system](https://transtrack.co/en/solution/order-planning-system) — `en`, 1,216 tokens, 1 env hits — keywords: `wastage`×1
11. [https://transtrack.co/en/solution/vehicle-surveillance-system](https://transtrack.co/en/solution/vehicle-surveillance-system) — `en`, 1,328 tokens, 1 env hits — keywords: `energy`×1
12. [https://transtrack.co/en/solution/fleet-command-center-dashboard](https://transtrack.co/en/solution/fleet-command-center-dashboard) — `en`, 1,079 tokens, 0 env hits
13. [https://transtrack.co/en/solution/transportation-management-system](https://transtrack.co/en/solution/transportation-management-system) — `en`, 1,416 tokens, 2 env hits — keywords: `waste`×1, `energy`×1
14. [https://transtrack.co/en/solution/car-rally](https://transtrack.co/en/solution/car-rally) — `en`, 664 tokens, 1 env hits — keywords: `rechargeable`×1
15. [https://transtrack.co/en/solution/driver-monitoring-system](https://transtrack.co/en/solution/driver-monitoring-system) — `en`, 551 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `waste` × 4
- `water` × 2
- `environmental` × 1
- `sustainability` × 1
- `environments` × 1
- `solar` × 1
- `wastage` × 1
- `rechargeable` × 1

## Dictionaries used

**English (CATA/LIWC)** — exact terms and stem prefixes (`*` = wildcard):

```
air, carbon, climate, conservation, conserve, conserved, conserves, conserving, eco-friendly, energy, erosion, greenlife, landscaping, natural, sustainability, sustainable,
biofertilizer*, biogas*, contaminat*, eco-activis*, ecolog*, emission*, emit*, energy-efficien*, environment*, erod*, externalit*, fertilis*, fertiliz*, pollut*, preserv*, purifi*, re-charge*, recharge*, recycl*, salvag*, solar*, toxic*, unpollut*, unspoil*, wast*, water*
```

**Vietnamese (mirror)** — phrase-level entries, kept verbatim in original Vietnamese:

```
không khí, phân bón sinh học, phân hữu cơ, khí sinh học, biogas, carbon, các-bon, khí hậu, bảo tồn, bảo vệ, gìn giữ, ô nhiễm, nhiễm bẩn, nhiễm độc, nhà hoạt động môi trường, thân thiện môi trường, thân thiện với môi trường, sinh thái, hệ sinh thái, phát thải, khí thải, lượng khí thải, không phát thải, năng lượng, tiết kiệm năng lượng, hiệu quả năng lượng, môi trường, xói mòn, ăn mòn, ngoại tác, ngoại ứng, phân bón, cuộc sống xanh, sống xanh, lối sống xanh, tăng trưởng xanh, năng lượng xanh, kinh tế xanh, phát triển xanh, công nghệ xanh, chuyển đổi xanh, cảnh quan, tự nhiên, thiên nhiên, giữ gìn, lọc nước, làm sạch, thanh lọc, sạc lại, nạp lại, tái chế, tận thu, mặt trời, năng lượng mặt trời, điện mặt trời, pin mặt trời, bền vững, phát triển bền vững, độc hại, chất độc, không ô nhiễm, hoang sơ, nguyên sơ, chất thải, rác thải, lãng phí, phế thải, rác, rác hữu cơ, nước, nước sạch, nguồn nước
```

## Methodology

- Crawler: requests + BeautifulSoup, default max 15 pages, same-domain internal links only.
- Page selection: try `/sitemap.xml` first; if absent, BFS from homepage. Both prioritize URL hints (about, sustainability, impact, mission, products, etc.).
- Skipped paths: `/privacy`, `/terms`, `/cookie`, `/legal`, `/careers`, `/contact`, paginated `/news/page/N` and `/blog/YYYY/`, plus binary file extensions.
- Text extraction: strip `<script>`, `<style>`, `<nav>`, `<footer>`, `<header>`, `<form>`, then collapse whitespace.
- Tokenization: lowercase, regex `[a-z0-9]+(?:-[a-z0-9]+)*` (preserves hyphenated tokens like `eco-friendly`).
- Language detection: `langdetect` on first 5,000 chars of combined text. `mixed` if top language confidence < 0.7.
- English dictionary: 16 exact terms + 26 stem prefixes (sourced from Master list → Dictionary tab).
- Vietnamese dictionary: ~72 phrase-level entries (mirror of EN dict).
- Per-page language detection (`langdetect`); pages tagged `vi` use VN dict, `en` use EN dict, `mixed` use both.
- VN word segmentation: `underthesea` (proper word boundaries for multi-syllable words like `môi trường`).
- EN env match: token == exact entry, OR token starts with a stem prefix (e.g., `pollut*` matches `pollution`).
- VN env match: phrase substring with Unicode word boundaries; longest-first to avoid double-counting overlaps.
- Soft hyphens (U+00AD) and zero-width spaces stripped from both source text and dictionary.
