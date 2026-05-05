# Word Count Report: https://www.nationaldebtrelief.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, es (primary: `en`)
- **translated:** 0
- **total_word_count:** 26,401
- **env_word_count:** 10
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://www.nationaldebtrelief.com/](https://www.nationaldebtrelief.com/)
- `es` → [https://www.nationaldebtrelief.com/es/](https://www.nationaldebtrelief.com/es/)

## Sources cited (pages crawled)

1. [https://nationaldebtrelief.com/](https://nationaldebtrelief.com/) — `en`, 1,374 tokens, 1 env hits — keywords: `environment`×1
2. [https://nationaldebtrelief.com/aboutus](https://nationaldebtrelief.com/aboutus) — `en`, 1,050 tokens, 1 env hits — keywords: `environment`×1
3. [https://nationaldebtrelief.com/aboutus/es](https://nationaldebtrelief.com/aboutus/es) — `es`, 1,940 tokens, 0 env hits
4. [https://nationaldebtrelief.com/aboutus/alex-kleyner](https://nationaldebtrelief.com/aboutus/alex-kleyner) — `en`, 489 tokens, 1 env hits — keywords: `environment`×1
5. [https://nationaldebtrelief.com/es/aboutus](https://nationaldebtrelief.com/es/aboutus) — `en`, 1,050 tokens, 1 env hits — keywords: `environment`×1
6. [https://nationaldebtrelief.com/es/aboutus/es](https://nationaldebtrelief.com/es/aboutus/es) — `es`, 1,940 tokens, 0 env hits
7. [https://nationaldebtrelief.com/es/aboutus/alex-kleyner](https://nationaldebtrelief.com/es/aboutus/alex-kleyner) — `en`, 489 tokens, 1 env hits — keywords: `environment`×1
8. [https://nationaldebtrelief.com/resources/personal-loan-debt-relief/title-loans](https://nationaldebtrelief.com/resources/personal-loan-debt-relief/title-loans) — `en`, 1,620 tokens, 0 env hits
9. [https://nationaldebtrelief.com/resources/debt-relief-settlement](https://nationaldebtrelief.com/resources/debt-relief-settlement) — `en`, 4,446 tokens, 0 env hits
10. [https://nationaldebtrelief.com/calculators](https://nationaldebtrelief.com/calculators) — `en`, 847 tokens, 0 env hits
11. [https://nationaldebtrelief.com/resources/business-debt-relief/small-business](https://nationaldebtrelief.com/resources/business-debt-relief/small-business) — `en`, 2,169 tokens, 0 env hits
12. [https://nationaldebtrelief.com/resources/unemployment-debt-relief/successful-application](https://nationaldebtrelief.com/resources/unemployment-debt-relief/successful-application) — `en`, 1,462 tokens, 0 env hits
13. [https://nationaldebtrelief.com/resources/marital-debt-relief/credit-card-debt-split](https://nationaldebtrelief.com/resources/marital-debt-relief/credit-card-debt-split) — `en`, 1,378 tokens, 2 env hits — keywords: `natural`×2
14. [https://nationaldebtrelief.com/resources/business-debt-relief](https://nationaldebtrelief.com/resources/business-debt-relief) — `en`, 4,342 tokens, 3 env hits — keywords: `air`×1, `eco-friendly`×1, `sustainable`×1
15. [https://nationaldebtrelief.com/resources/credit-card-debt-relief/debt-forgiveness](https://nationaldebtrelief.com/resources/credit-card-debt-relief/debt-forgiveness) — `en`, 1,805 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `natural` × 2
- `air` × 1
- `eco-friendly` × 1
- `sustainable` × 1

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
