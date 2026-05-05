# Word Count Report: https://www.superchargerventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,035
- **env_word_count:** 3
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://superchargerventures.com/](https://superchargerventures.com/) — `en`, 529 tokens, 0 env hits
2. [https://superchargerventures.com/about](https://superchargerventures.com/about) — `en`, 466 tokens, 3 env hits — keywords: `environments`×2, `sustainable`×1
3. [https://superchargerventures.com/about.literatu.com](https://superchargerventures.com/about.literatu.com) — `?`, 0 tokens, 0 env hits
4. [https://superchargerventures.com/supercharger-ventures-malta-accelerator](https://superchargerventures.com/supercharger-ventures-malta-accelerator) — `en`, 543 tokens, 0 env hits
5. [https://superchargerventures.com/alumni](https://superchargerventures.com/alumni) — `en`, 83 tokens, 0 env hits
6. [https://superchargerventures.com/alumnis/notesgen](https://superchargerventures.com/alumnis/notesgen) — `en`, 43 tokens, 0 env hits
7. [https://superchargerventures.com/blog-news](https://superchargerventures.com/blog-news) — `en`, 79 tokens, 0 env hits
8. [https://superchargerventures.com/www.class-proxima.com](https://superchargerventures.com/www.class-proxima.com) — `?`, 0 tokens, 0 env hits
9. [https://superchargerventures.com/mentors](https://superchargerventures.com/mentors) — `en`, 655 tokens, 0 env hits
10. [https://superchargerventures.com/investor-club](https://superchargerventures.com/investor-club) — `en`, 475 tokens, 0 env hits
11. [https://superchargerventures.com/the-sandbox](https://superchargerventures.com/the-sandbox) — `en`, 211 tokens, 0 env hits
12. [https://superchargerventures.com/cohortx](https://superchargerventures.com/cohortx) — `en`, 856 tokens, 0 env hits
13. [https://superchargerventures.com/www.edutinker.com](https://superchargerventures.com/www.edutinker.com) — `?`, 0 tokens, 0 env hits
14. [https://superchargerventures.com/fund](https://superchargerventures.com/fund) — `en`, 95 tokens, 0 env hits
15. [https://superchargerventures.com/Spiky.ai](https://superchargerventures.com/Spiky.ai) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 2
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
