# Word Count Report: https://www.dibee.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 8,590
- **env_word_count:** 99
- **env_orientation_raw:** 1.15%

## Multi-language alternates declared by site

- `vi` → [https://dibee.vn/](https://dibee.vn/)

## Sources cited (pages crawled)

1. [https://dibee.vn/](https://dibee.vn/) — `vi`, 323 tokens, 8 env hits — keywords: `phát triển bền vững`×5, `phát thải`×1, `lãng phí`×1, `carbon`×1
2. [https://dibee.vn/about?lang=vi](https://dibee.vn/about?lang=vi) — `en`, 208 tokens, 0 env hits
3. [https://dibee.vn/sustainability-tools?lang=vi](https://dibee.vn/sustainability-tools?lang=vi) — `en`, 1,031 tokens, 41 env hits — keywords: `emissions`×16, `sustainability`×9, `environmental`×6, `carbon`×5, `emission`×4, `sustainable`×1
4. [https://dibee.vn/about](https://dibee.vn/about) — `en`, 208 tokens, 0 env hits
5. [https://dibee.vn/sustainability-tools](https://dibee.vn/sustainability-tools) — `en`, 1,031 tokens, 41 env hits — keywords: `emissions`×16, `sustainability`×9, `environmental`×6, `carbon`×5, `emission`×4, `sustainable`×1
6. [https://dibee.vn/blog?lang=vi](https://dibee.vn/blog?lang=vi) — `en`, 234 tokens, 0 env hits
7. [https://dibee.vn/become-our-referrer?lang=vi](https://dibee.vn/become-our-referrer?lang=vi) — `en`, 587 tokens, 0 env hits
8. [https://dibee.vn/gps-partners?lang=vi](https://dibee.vn/gps-partners?lang=vi) — `en`, 37 tokens, 0 env hits
9. [https://dibee.vn/?lang=vi](https://dibee.vn/?lang=vi) — `en`, 283 tokens, 6 env hits — keywords: `sustainability`×4, `carbon`×1, `waste`×1
10. [https://dibee.vn/fuel-payment-management?lang=vi](https://dibee.vn/fuel-payment-management?lang=vi) — `en`, 1,835 tokens, 0 env hits
11. [https://dibee.vn/success-stories?lang=vi](https://dibee.vn/success-stories?lang=vi) — `en`, 71 tokens, 0 env hits
12. [https://dibee.vn/fuel-partners?lang=vi](https://dibee.vn/fuel-partners?lang=vi) — `en`, 71 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://dibee.vn/support?lang=vi](https://dibee.vn/support?lang=vi) — `en`, 74 tokens, 0 env hits
14. [https://dibee.vn/post/enhance-transparency-digital-transformation-company-ready-for-cashless-payment?lang=en](https://dibee.vn/post/enhance-transparency-digital-transformation-company-ready-for-cashless-payment?lang=en) — `en`, 762 tokens, 2 env hits — keywords: `wasting`×1, `sustainable`×1
15. [https://dibee.vn/solutions?utm_source=Dibee&utm_medium=blog](https://dibee.vn/solutions?utm_source=Dibee&utm_medium=blog) — `en`, 1,835 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emissions` × 32
- `sustainability` × 22
- `carbon` × 12
- `environmental` × 12
- `emission` × 8
- `phát triển bền vững` × 5
- `sustainable` × 4
- `phát thải` × 1
- `lãng phí` × 1
- `waste` × 1
- `wasting` × 1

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
