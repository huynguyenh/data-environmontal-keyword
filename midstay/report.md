# Word Count Report: https://www.midstay.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,576
- **env_word_count:** 43
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://midstay.com/](https://midstay.com/)

## Sources cited (pages crawled)

1. [https://midstay.com/](https://midstay.com/) — `en`, 1,939 tokens, 0 env hits
2. [https://midstay.com/about-us](https://midstay.com/about-us) — `en`, 4,178 tokens, 7 env hits — keywords: `environments`×4, `environment`×1, `water`×1, `natural`×1
3. [https://midstay.com/company-offsite](https://midstay.com/company-offsite) — `en`, 3,107 tokens, 4 env hits — keywords: `environment`×1, `recharged`×1, `waterfalls`×1, `recharge`×1
4. [https://midstay.com/use-cases](https://midstay.com/use-cases) — `en`, 1,252 tokens, 0 env hits
5. [https://midstay.com/services](https://midstay.com/services) — `?`, 0 tokens, 0 env hits
6. [https://midstay.com/blog](https://midstay.com/blog) — `en`, 1,282 tokens, 0 env hits
7. [https://midstay.com/team-retreat/locations/europe](https://midstay.com/team-retreat/locations/europe) — `en`, 1,197 tokens, 1 env hits — keywords: `natural`×1
8. [https://midstay.com/team-retreat/locations/india](https://midstay.com/team-retreat/locations/india) — `en`, 1,087 tokens, 2 env hits — keywords: `natural`×1, `eco-friendly`×1
9. [https://midstay.com/team-retreat/locations/indonesia](https://midstay.com/team-retreat/locations/indonesia) — `en`, 1,019 tokens, 1 env hits — keywords: `water`×1
10. [https://midstay.com/team-retreat/rewards-program](https://midstay.com/team-retreat/rewards-program) — `en`, 1,260 tokens, 0 env hits
11. [https://midstay.com/team-building-retreat](https://midstay.com/team-building-retreat) — `en`, 3,123 tokens, 4 env hits — keywords: `environment`×1, `recharged`×1, `waterfalls`×1, `recharge`×1
12. [https://midstay.com/team-building-activities](https://midstay.com/team-building-activities) — `en`, 1,946 tokens, 13 env hits — keywords: `water`×7, `watersport`×2, `sustainable`×1, `conservation`×1, `environment`×1, `air`×1
13. [https://midstay.com/team-building-activities/environment-day-in-hanoi](https://midstay.com/team-building-activities/environment-day-in-hanoi) — `en`, 1,051 tokens, 11 env hits — keywords: `environment`×5, `water`×2, `waste`×1, `sustainable`×1, `environmental`×1, `sustainability`×1
14. [https://midstay.com/team-building-activities/impact-race-in-ho-chi-minh-city](https://midstay.com/team-building-activities/impact-race-in-ho-chi-minh-city) — `en`, 1,136 tokens, 0 env hits
15. [https://midstay.com/team-retreat/locations/malaysia](https://midstay.com/team-retreat/locations/malaysia) — `en`, 999 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 11
- `environment` × 9
- `environments` × 4
- `natural` × 3
- `recharged` × 2
- `waterfalls` × 2
- `recharge` × 2
- `sustainable` × 2
- `watersport` × 2
- `eco-friendly` × 1
- `conservation` × 1
- `air` × 1
- `waste` × 1
- `environmental` × 1
- `sustainability` × 1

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
