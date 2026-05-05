# Word Count Report: https://www.acherontrading.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,490
- **env_word_count:** 10
- **env_orientation_raw:** 0.12%

## Sources cited (pages crawled)

1. [https://acherontrading.com/](https://acherontrading.com/) — `en`, 159 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://acherontrading.com/sustainability-indicators](https://acherontrading.com/sustainability-indicators) — `en`, 8 tokens, 2 env hits — keywords: `sustainability`×2
3. [https://acherontrading.com/about](https://acherontrading.com/about) — `en`, 334 tokens, 0 env hits
4. [https://acherontrading.com/verification-center](https://acherontrading.com/verification-center) — `en`, 51 tokens, 0 env hits
5. [https://acherontrading.com/managed-execution](https://acherontrading.com/managed-execution) — `en`, 163 tokens, 1 env hits — keywords: `environment`×1
6. [https://acherontrading.com/conflicts-of-interest-disclosure](https://acherontrading.com/conflicts-of-interest-disclosure) — `en`, 1,432 tokens, 2 env hits — keywords: `natural`×2
7. [https://acherontrading.com/principal-market-making](https://acherontrading.com/principal-market-making) — `en`, 159 tokens, 0 env hits
8. [https://acherontrading.com/designated-market-making](https://acherontrading.com/designated-market-making) — `en`, 150 tokens, 0 env hits
9. [https://acherontrading.com/complaints-policy](https://acherontrading.com/complaints-policy) — `en`, 515 tokens, 0 env hits
10. [https://acherontrading.com/pricing-costs-and-fees](https://acherontrading.com/pricing-costs-and-fees) — `en`, 222 tokens, 0 env hits
11. [https://acherontrading.com/blog](https://acherontrading.com/blog) — `en`, 2,603 tokens, 2 env hits — keywords: `sustainable`×1, `natural`×1
12. [https://acherontrading.com/command-station](https://acherontrading.com/command-station) — `en`, 371 tokens, 0 env hits
13. [https://acherontrading.com/blog?category=company_updates](https://acherontrading.com/blog?category=company_updates) — `en`, 197 tokens, 1 env hits — keywords: `natural`×1
14. [https://acherontrading.com/blog?category=weekly_updates](https://acherontrading.com/blog?category=weekly_updates) — `en`, 944 tokens, 0 env hits
15. [https://acherontrading.com/blog?category=thought_leadership](https://acherontrading.com/blog?category=thought_leadership) — `en`, 1,182 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `sustainable` × 3
- `sustainability` × 2
- `environment` × 1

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
