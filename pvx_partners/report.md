# Word Count Report: https://www.pvxpartners.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,741
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://pvxpartners.com/](https://pvxpartners.com/)

## Sources cited (pages crawled)

1. [https://pvxpartners.com/](https://pvxpartners.com/) — `en`, 667 tokens, 1 env hits — keywords: `environments`×1
2. [https://pvxpartners.com/about-us](https://pvxpartners.com/about-us) — `en`, 139 tokens, 0 env hits
3. [https://pvxpartners.com/blog](https://pvxpartners.com/blog) — `en`, 713 tokens, 0 env hits
4. [https://pvxpartners.com/funding](https://pvxpartners.com/funding) — `en`, 423 tokens, 0 env hits
5. [https://pvxpartners.com/lambda](https://pvxpartners.com/lambda) — `en`, 141 tokens, 0 env hits
6. [https://pvxpartners.com/team](https://pvxpartners.com/team) — `en`, 239 tokens, 0 env hits
7. [https://pvxpartners.com/cdn-cgi/l/email-protection](https://pvxpartners.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
8. [https://pvxpartners.com/case-study](https://pvxpartners.com/case-study) — `en`, 206 tokens, 0 env hits
9. [https://pvxpartners.com/faq](https://pvxpartners.com/faq) — `en`, 1,208 tokens, 2 env hits — keywords: `conserved`×2
10. [https://pvxpartners.com/blog/pvx-manifesto](https://pvxpartners.com/blog/pvx-manifesto) — `en`, 1,191 tokens, 2 env hits — keywords: `preserves`×1, `sustainable`×1
11. [https://pvxpartners.com/blog/seed-round](https://pvxpartners.com/blog/seed-round) — `en`, 570 tokens, 0 env hits
12. [https://pvxpartners.com/blog/introducing-pvx-lambda](https://pvxpartners.com/blog/introducing-pvx-lambda) — `en`, 564 tokens, 0 env hits
13. [https://pvxpartners.com/blog/the-right-financing-at-the-right-stage](https://pvxpartners.com/blog/the-right-financing-at-the-right-stage) — `en`, 1,674 tokens, 1 env hits — keywords: `waters`×1
14. [https://pvxpartners.com/blog/introducing-lambda](https://pvxpartners.com/blog/introducing-lambda) — `en`, 1,505 tokens, 0 env hits
15. [https://pvxpartners.com/blog/consumer-app-watchlist-june-2025](https://pvxpartners.com/blog/consumer-app-watchlist-june-2025) — `en`, 1,501 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `conserved` × 2
- `environments` × 1
- `preserves` × 1
- `sustainable` × 1
- `waters` × 1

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
