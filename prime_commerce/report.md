# Word Count Report: https://www.primecommerce.asia

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** vi, en, ja, vi-vn (primary: `vi`)
- **translated:** 0
- **total_word_count:** 6,858
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `vi` → [https://primecommerce.asia](https://primecommerce.asia)
- `en` → [https://primecommerce.asia/en](https://primecommerce.asia/en)
- `ja` → [https://primecommerce.asia/jpn](https://primecommerce.asia/jpn)
- `vi-vn` → _(location unknown)_

## Sources cited (pages crawled)

1. [https://primecommerce.asia/en](https://primecommerce.asia/en) — `en`, 538 tokens, 0 env hits
2. [https://primecommerce.asia/en/about](https://primecommerce.asia/en/about) — `en`, 272 tokens, 0 env hits
3. [https://primecommerce.asia/about](https://primecommerce.asia/about) — `vi`, 249 tokens, 2 env hits — keywords: `nước`×2
4. [https://primecommerce.asia/jpn/about](https://primecommerce.asia/jpn/about) — `ja`, 90 tokens, 0 env hits
5. [https://primecommerce.asia/en/services/rich-media-1](https://primecommerce.asia/en/services/rich-media-1) — `en`, 496 tokens, 0 env hits
6. [https://primecommerce.asia/en/services/e-commerce-services-2](https://primecommerce.asia/en/services/e-commerce-services-2) — `en`, 498 tokens, 0 env hits
7. [https://primecommerce.asia/en/services/website-development-3](https://primecommerce.asia/en/services/website-development-3) — `en`, 456 tokens, 0 env hits
8. [https://primecommerce.asia/en/services/mobile-app-development-4](https://primecommerce.asia/en/services/mobile-app-development-4) — `en`, 511 tokens, 0 env hits
9. [https://primecommerce.asia/en/clients](https://primecommerce.asia/en/clients) — `vi`, 238 tokens, 0 env hits
10. [https://primecommerce.asia/en/prime-influencer](https://primecommerce.asia/en/prime-influencer) — `en`, 713 tokens, 0 env hits
11. [https://primecommerce.asia/en/ecom-seller](https://primecommerce.asia/en/ecom-seller) — `en`, 559 tokens, 0 env hits
12. [https://primecommerce.asia/en/prime-distribution](https://primecommerce.asia/en/prime-distribution) — `en`, 606 tokens, 0 env hits
13. [https://primecommerce.asia/en/certifications](https://primecommerce.asia/en/certifications) — `en`, 264 tokens, 0 env hits
14. [https://primecommerce.asia/en/prime-dashboard](https://primecommerce.asia/en/prime-dashboard) — `en`, 739 tokens, 0 env hits
15. [https://primecommerce.asia/en/prime-crm](https://primecommerce.asia/en/prime-crm) — `en`, 629 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `nước` × 2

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
