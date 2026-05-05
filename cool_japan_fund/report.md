# Word Count Report: https://www.cj-fund.co.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 5,848
- **env_word_count:** 3
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `ja` → [https://cj-fund.co.jp/](https://cj-fund.co.jp/)

## Sources cited (pages crawled)

1. [https://cj-fund.co.jp/](https://cj-fund.co.jp/) — `pt`, 653 tokens, 0 env hits
2. [https://cj-fund.co.jp/about/cjfund.html](https://cj-fund.co.jp/about/cjfund.html) — `pt`, 488 tokens, 0 env hits
3. [https://cj-fund.co.jp/about](https://cj-fund.co.jp/about) — `pt`, 254 tokens, 0 env hits
4. [https://cj-fund.co.jp/about/privatefund.html](https://cj-fund.co.jp/about/privatefund.html) — `pt`, 484 tokens, 0 env hits
5. [https://cj-fund.co.jp/about/message.html](https://cj-fund.co.jp/about/message.html) — `pt`, 541 tokens, 0 env hits
6. [https://cj-fund.co.jp/about/organization.html](https://cj-fund.co.jp/about/organization.html) — `pt`, 306 tokens, 0 env hits
7. [https://cj-fund.co.jp/about/stockholder.html](https://cj-fund.co.jp/about/stockholder.html) — `pt`, 296 tokens, 0 env hits
8. [https://cj-fund.co.jp/about/scheme.html](https://cj-fund.co.jp/about/scheme.html) — `pt`, 256 tokens, 0 env hits
9. [https://cj-fund.co.jp/about/company.html](https://cj-fund.co.jp/about/company.html) — `pt`, 356 tokens, 0 env hits
10. [https://cj-fund.co.jp/about/management.html](https://cj-fund.co.jp/about/management.html) — `pt`, 355 tokens, 0 env hits
11. [https://cj-fund.co.jp/about/committee.html](https://cj-fund.co.jp/about/committee.html) — `pt`, 363 tokens, 0 env hits
12. [https://cj-fund.co.jp/en/about](https://cj-fund.co.jp/en/about) — `en`, 171 tokens, 0 env hits
13. [https://cj-fund.co.jp/en/about/cjfund.html](https://cj-fund.co.jp/en/about/cjfund.html) — `en`, 484 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://cj-fund.co.jp/en/about/message.html](https://cj-fund.co.jp/en/about/message.html) — `en`, 550 tokens, 2 env hits — keywords: `environment`×2
15. [https://cj-fund.co.jp/en/about/company.html](https://cj-fund.co.jp/en/about/company.html) — `en`, 291 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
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
