# Word Count Report: https://www.parknparcel.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,455
- **env_word_count:** 6
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://parknparcel.com.sg/](https://parknparcel.com.sg/)

## Sources cited (pages crawled)

1. [https://parknparcel.com.sg/](https://parknparcel.com.sg/) — `en`, 312 tokens, 0 env hits
2. [https://parknparcel.com.sg/about-us](https://parknparcel.com.sg/about-us) — `en`, 657 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1
3. [https://parknparcel.com.sg/drive-with-us](https://parknparcel.com.sg/drive-with-us) — `en`, 75 tokens, 0 env hits
4. [https://parknparcel.com.sg/last-mile-delivery](https://parknparcel.com.sg/last-mile-delivery) — `en`, 304 tokens, 1 env hits — keywords: `eco-friendly`×1
5. [https://parknparcel.com.sg/parker-point](https://parknparcel.com.sg/parker-point) — `en`, 215 tokens, 3 env hits — keywords: `eco-friendly`×2, `emissions`×1
6. [https://parknparcel.com.sg/parker-point-signup](https://parknparcel.com.sg/parker-point-signup) — `en`, 265 tokens, 0 env hits
7. [https://parknparcel.com.sg/fulfillment](https://parknparcel.com.sg/fulfillment) — `en`, 143 tokens, 0 env hits
8. [https://parknparcel.com.sg/track](https://parknparcel.com.sg/track) — `en`, 6 tokens, 0 env hits
9. [https://parknparcel.com.sg/promotions](https://parknparcel.com.sg/promotions) — `en`, 53 tokens, 0 env hits
10. [https://parknparcel.com.sg/rewarding](https://parknparcel.com.sg/rewarding) — `en`, 110 tokens, 0 env hits
11. [https://parknparcel.com.sg/top-up](https://parknparcel.com.sg/top-up) — `en`, 75 tokens, 0 env hits
12. [https://parknparcel.com.sg/referral](https://parknparcel.com.sg/referral) — `en`, 93 tokens, 0 env hits
13. [https://parknparcel.com.sg/guides](https://parknparcel.com.sg/guides) — `en`, 393 tokens, 0 env hits
14. [https://parknparcel.com.sg/parker-point-order-guide](https://parknparcel.com.sg/parker-point-order-guide) — `en`, 392 tokens, 0 env hits
15. [https://parknparcel.com.sg/home-delivery-order-guide](https://parknparcel.com.sg/home-delivery-order-guide) — `en`, 362 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `eco-friendly` × 3
- `emissions` × 2
- `carbon` × 1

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
