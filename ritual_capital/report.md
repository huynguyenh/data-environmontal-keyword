# Word Count Report: https://www.ritualcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,900
- **env_word_count:** 29
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://ritualcapital.com/](https://ritualcapital.com/)

## Sources cited (pages crawled)

1. [https://ritualcapital.com/](https://ritualcapital.com/) — `en`, 617 tokens, 0 env hits
2. [https://ritualcapital.com/companies](https://ritualcapital.com/companies) — `en`, 16,271 tokens, 24 env hits — keywords: `sustainable`×5, `environment`×5, `natural`×4, `wasted`×3, `environments`×2, `waste`×2, `wasting`×1, `energy`×1, `sustainability`×1
3. [https://ritualcapital.com/blog](https://ritualcapital.com/blog) — `en`, 133 tokens, 0 env hits
4. [https://ritualcapital.com/how-we-help](https://ritualcapital.com/how-we-help) — `en`, 391 tokens, 0 env hits
5. [https://ritualcapital.com/marketing-toolkit](https://ritualcapital.com/marketing-toolkit) — `en`, 77 tokens, 0 env hits
6. [https://ritualcapital.com/companies/caladanbio](https://ritualcapital.com/companies/caladanbio) — `en`, 397 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://ritualcapital.com/companies/outset](https://ritualcapital.com/companies/outset) — `en`, 376 tokens, 0 env hits
8. [https://ritualcapital.com/companies/agentive](https://ritualcapital.com/companies/agentive) — `en`, 389 tokens, 1 env hits — keywords: `wasting`×1
9. [https://ritualcapital.com/companies/automorphic](https://ritualcapital.com/companies/automorphic) — `en`, 9 tokens, 0 env hits
10. [https://ritualcapital.com/companies/drymerge](https://ritualcapital.com/companies/drymerge) — `en`, 389 tokens, 1 env hits — keywords: `natural`×1
11. [https://ritualcapital.com/companies/granzabio](https://ritualcapital.com/companies/granzabio) — `en`, 479 tokens, 1 env hits — keywords: `natural`×1
12. [https://ritualcapital.com/companies/magicstory](https://ritualcapital.com/companies/magicstory) — `en`, 492 tokens, 0 env hits
13. [https://ritualcapital.com/companies/metalware](https://ritualcapital.com/companies/metalware) — `mixed`, 6 tokens, 0 env hits
14. [https://ritualcapital.com/companies/parcelbio](https://ritualcapital.com/companies/parcelbio) — `en`, 481 tokens, 0 env hits
15. [https://ritualcapital.com/companies/piramidal](https://ritualcapital.com/companies/piramidal) — `en`, 393 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `natural` × 6
- `environment` × 5
- `wasted` × 3
- `wasting` × 2
- `environments` × 2
- `waste` × 2
- `energy` × 1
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
