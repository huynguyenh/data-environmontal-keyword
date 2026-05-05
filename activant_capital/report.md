# Word Count Report: https://www.activantcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,566
- **env_word_count:** 50
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://activantcapital.com/](https://activantcapital.com/)

## Sources cited (pages crawled)

1. [https://activantcapital.com/](https://activantcapital.com/) — `en`, 432 tokens, 0 env hits
2. [https://activantcapital.com/about](https://activantcapital.com/about) — `en`, 69 tokens, 0 env hits
3. [https://activantcapital.com/research/the-ai-pricing-cliff-no-one-wants-to-talk-about](https://activantcapital.com/research/the-ai-pricing-cliff-no-one-wants-to-talk-about) — `en`, 2,581 tokens, 3 env hits — keywords: `environment`×2, `sustainable`×1
4. [https://activantcapital.com/research/selling-ai-native-service-now](https://activantcapital.com/research/selling-ai-native-service-now) — `en`, 5,169 tokens, 7 env hits — keywords: `waste`×2, `wasted`×1, `environments`×1, `climate`×1, `natural`×1, `preserving`×1
5. [https://activantcapital.com/companies/owner](https://activantcapital.com/companies/owner) — `en`, 150 tokens, 0 env hits
6. [https://activantcapital.com/research/conversational-analytics](https://activantcapital.com/research/conversational-analytics) — `en`, 3,129 tokens, 9 env hits — keywords: `natural`×7, `environments`×1, `environment`×1
7. [https://activantcapital.com/companies/celonis](https://activantcapital.com/companies/celonis) — `en`, 336 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://activantcapital.com/research/global-mega-trends-2026](https://activantcapital.com/research/global-mega-trends-2026) — `en`, 4,229 tokens, 29 env hits — keywords: `energy`×14, `water`×7, `environment`×3, `environments`×2, `sustainability`×1, `sustainable`×1, `recycled`×1
9. [https://activantcapital.com/research](https://activantcapital.com/research) — `en`, 1,437 tokens, 1 env hits — keywords: `energy`×1
10. [https://activantcapital.com/companies/hybris](https://activantcapital.com/companies/hybris) — `en`, 134 tokens, 0 env hits
11. [https://activantcapital.com/team](https://activantcapital.com/team) — `en`, 237 tokens, 0 env hits
12. [https://activantcapital.com/companies/deliverr](https://activantcapital.com/companies/deliverr) — `en`, 361 tokens, 0 env hits
13. [https://activantcapital.com/companies/XOPS](https://activantcapital.com/companies/XOPS) — `en`, 132 tokens, 0 env hits
14. [https://activantcapital.com/companies/sardine](https://activantcapital.com/companies/sardine) — `en`, 324 tokens, 0 env hits
15. [https://activantcapital.com/research/stablecoins-enabling-direct-flights](https://activantcapital.com/research/stablecoins-enabling-direct-flights) — `en`, 5,846 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 15
- `natural` × 8
- `water` × 7
- `environment` × 6
- `environments` × 4
- `sustainable` × 3
- `waste` × 2
- `wasted` × 1
- `climate` × 1
- `preserving` × 1
- `sustainability` × 1
- `recycled` × 1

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
