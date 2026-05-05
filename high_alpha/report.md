# Word Count Report: https://www.highalpha.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 29,700
- **env_word_count:** 22
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://highalpha.com/](https://highalpha.com/)

## Sources cited (pages crawled)

1. [https://highalpha.com/](https://highalpha.com/) — `en`, 226 tokens, 0 env hits
2. [https://highalpha.com/about](https://highalpha.com/about) — `en`, 482 tokens, 1 env hits — keywords: `environments`×1
3. [https://highalpha.com/team](https://highalpha.com/team) — `en`, 283 tokens, 0 env hits
4. [https://highalpha.com/news](https://highalpha.com/news) — `en`, 4,178 tokens, 1 env hits — keywords: `waste`×1
5. [https://highalpha.com/events](https://highalpha.com/events) — `en`, 3,960 tokens, 3 env hits — keywords: `climate`×3
6. [https://highalpha.com/companies](https://highalpha.com/companies) — `en`, 5,736 tokens, 11 env hits — keywords: `environmental`×2, `environment`×2, `climate`×2, `preserve`×1, `environments`×1, `sustainability`×1, `waste`×1, `emission`×1
7. [https://highalpha.com/capital](https://highalpha.com/capital) — `en`, 282 tokens, 0 env hits
8. [https://highalpha.com/2024-saas-benchmarks-report](https://highalpha.com/2024-saas-benchmarks-report) — `en`, 2,444 tokens, 1 env hits — keywords: `environment`×1
9. [https://highalpha.com/studio](https://highalpha.com/studio) — `en`, 345 tokens, 0 env hits
10. [https://highalpha.com/saas-benchmarks](https://highalpha.com/saas-benchmarks) — `en`, 2,444 tokens, 1 env hits — keywords: `environment`×1
11. [https://highalpha.com/blog](https://highalpha.com/blog) — `en`, 4,261 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://highalpha.com/recap/happier-employees-secrets-company-culture](https://highalpha.com/recap/happier-employees-secrets-company-culture) — `en`, 100 tokens, 0 env hits
13. [https://highalpha.com/recap/product-marketing-best-practices](https://highalpha.com/recap/product-marketing-best-practices) — `en`, 877 tokens, 0 env hits
14. [https://highalpha.com/recap/service-members-in-the-tech-workforce-enhancing-workforce-inclusion](https://highalpha.com/recap/service-members-in-the-tech-workforce-enhancing-workforce-inclusion) — `en`, 3,960 tokens, 3 env hits — keywords: `climate`×3
15. [https://highalpha.com/recap/the-journey-to-productmarket-fit](https://highalpha.com/recap/the-journey-to-productmarket-fit) — `en`, 122 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 8
- `environment` × 4
- `environments` × 2
- `waste` × 2
- `environmental` × 2
- `preserve` × 1
- `sustainability` × 1
- `emission` × 1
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
