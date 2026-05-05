# Word Count Report: https://www.aitreat.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,974
- **env_word_count:** 2
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://aitreat.com/](https://aitreat.com/)

## Sources cited (pages crawled)

1. [https://aitreat.com/](https://aitreat.com/) — `en`, 162 tokens, 0 env hits
2. [https://aitreat.com/about-emma](https://aitreat.com/about-emma) — `en`, 537 tokens, 0 env hits
3. [https://aitreat.com/about-us](https://aitreat.com/about-us) — `en`, 323 tokens, 0 env hits
4. [https://aitreat.com/post/your-title-what-s-your-blog-about](https://aitreat.com/post/your-title-what-s-your-blog-about) — `en`, 270 tokens, 0 env hits
5. [https://aitreat.com/copy-of-about-emma-1](https://aitreat.com/copy-of-about-emma-1) — `en`, 533 tokens, 0 env hits
6. [https://aitreat.com/copy-of-about-emma](https://aitreat.com/copy-of-about-emma) — `mixed`, 109 tokens, 0 env hits
7. [https://aitreat.com/copy-of-about-us](https://aitreat.com/copy-of-about-us) — `zh-cn`, 44 tokens, 0 env hits
8. [https://aitreat.com/copy-of-home-2](https://aitreat.com/copy-of-home-2) — `en`, 5 tokens, 0 env hits
9. [https://aitreat.com/media](https://aitreat.com/media) — `en`, 241 tokens, 0 env hits
10. [https://aitreat.com/sports](https://aitreat.com/sports) — `en`, 361 tokens, 2 env hits — keywords: `conserve`×1, `energy`×1
11. [https://aitreat.com/our-advisor](https://aitreat.com/our-advisor) — `en`, 341 tokens, 0 env hits
12. [https://aitreat.com/wellness](https://aitreat.com/wellness) — `en`, 371 tokens, 0 env hits
13. [https://aitreat.com/treatment](https://aitreat.com/treatment) — `en`, 303 tokens, 0 env hits
14. [https://aitreat.com/premium](https://aitreat.com/premium) — `en`, 273 tokens, 0 env hits
15. [https://aitreat.com/clinical-evidence](https://aitreat.com/clinical-evidence) — `en`, 101 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `conserve` × 1
- `energy` × 1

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
