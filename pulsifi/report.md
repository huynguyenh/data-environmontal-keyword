# Word Count Report: https://www.pulsifi.me

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, es, fr (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,602
- **env_word_count:** 8
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://pulsifi.me/](https://pulsifi.me/)
- `es` → [https://pulsifi.me/es/](https://pulsifi.me/es/)
- `fr` → [https://pulsifi.me/fr/](https://pulsifi.me/fr/)

## Sources cited (pages crawled)

1. [https://pulsifi.me/](https://pulsifi.me/) — `en`, 991 tokens, 0 env hits
2. [https://pulsifi.me/about-us](https://pulsifi.me/about-us) — `en`, 507 tokens, 0 env hits
3. [https://pulsifi.me/social-distancing-how-it-is-impacting-your-organization-and-3-approaches-to-tackle-it](https://pulsifi.me/social-distancing-how-it-is-impacting-your-organization-and-3-approaches-to-tackle-it) — `en`, 1,230 tokens, 1 env hits — keywords: `environment`×1
4. [https://pulsifi.me/glossary](https://pulsifi.me/glossary) — `en`, 705 tokens, 0 env hits
5. [https://pulsifi.me/frequently-asked-questions](https://pulsifi.me/frequently-asked-questions) — `en`, 874 tokens, 0 env hits
6. [https://pulsifi.me/newsroom](https://pulsifi.me/newsroom) — `en`, 1,818 tokens, 2 env hits — keywords: `energy`×2
7. [https://pulsifi.me/talent-mapping](https://pulsifi.me/talent-mapping) — `en`, 953 tokens, 1 env hits — keywords: `wastage`×1
8. [https://pulsifi.me/es](https://pulsifi.me/es) — `es`, 1,379 tokens, 0 env hits
9. [https://pulsifi.me/predictive-hiring](https://pulsifi.me/predictive-hiring) — `en`, 582 tokens, 0 env hits
10. [https://pulsifi.me/fr](https://pulsifi.me/fr) — `fr`, 1,449 tokens, 0 env hits
11. [https://pulsifi.me/workshops](https://pulsifi.me/workshops) — `en`, 356 tokens, 1 env hits — keywords: `environment`×1
12. [https://pulsifi.me/support](https://pulsifi.me/support) — `?`, 0 tokens, 0 env hits
13. [https://pulsifi.me/role-fit-and-organizational-fit-analytics](https://pulsifi.me/role-fit-and-organizational-fit-analytics) — `en`, 634 tokens, 1 env hits — keywords: `environment`×1
14. [https://pulsifi.me/data-security-and-privacy](https://pulsifi.me/data-security-and-privacy) — `en`, 150 tokens, 0 env hits
15. [https://pulsifi.me/online-assessments](https://pulsifi.me/online-assessments) — `en`, 974 tokens, 2 env hits — keywords: `environments`×2

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `energy` × 2
- `environments` × 2
- `wastage` × 1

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
