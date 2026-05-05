# Word Count Report: https://www.dimsumwarriors.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,027
- **env_word_count:** 6
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://dimsumwarriors.com/](https://dimsumwarriors.com/)

## Sources cited (pages crawled)

1. [https://dimsumwarriors.com/](https://dimsumwarriors.com/) — `en`, 495 tokens, 0 env hits
2. [https://dimsumwarriors.com/about-us](https://dimsumwarriors.com/about-us) — `en`, 536 tokens, 0 env hits
3. [https://dimsumwarriors.com/web](https://dimsumwarriors.com/web) — `en`, 25 tokens, 0 env hits
4. [https://dimsumwarriors.com/videos](https://dimsumwarriors.com/videos) — `en`, 213 tokens, 0 env hits
5. [https://dimsumwarriors.com/password-reset](https://dimsumwarriors.com/password-reset) — `en`, 47 tokens, 0 env hits
6. [https://dimsumwarriors.com/taiwan](https://dimsumwarriors.com/taiwan) — `ko`, 77 tokens, 0 env hits
7. [https://dimsumwarriors.com/reviews](https://dimsumwarriors.com/reviews) — `en`, 1,581 tokens, 0 env hits
8. [https://dimsumwarriors.com/app-member-only](https://dimsumwarriors.com/app-member-only) — `en`, 25 tokens, 0 env hits
9. [https://dimsumwarriors.com/chinese-chengyu-dictionary-cartoons](https://dimsumwarriors.com/chinese-chengyu-dictionary-cartoons) — `vi`, 174 tokens, 0 env hits
10. [https://dimsumwarriors.com/schools-chinese-resources](https://dimsumwarriors.com/schools-chinese-resources) — `en`, 1,196 tokens, 0 env hits
11. [https://dimsumwarriors.com/chengyu-blog](https://dimsumwarriors.com/chengyu-blog) — `en`, 926 tokens, 0 env hits
12. [https://dimsumwarriors.com/funnystories](https://dimsumwarriors.com/funnystories) — `en`, 827 tokens, 3 env hits — keywords: `environment-friendly`×2, `air`×1
13. [https://dimsumwarriors.com/howitworks](https://dimsumwarriors.com/howitworks) — `en`, 766 tokens, 0 env hits
14. [https://dimsumwarriors.com/shopdem](https://dimsumwarriors.com/shopdem) — `en`, 278 tokens, 0 env hits
15. [https://dimsumwarriors.com/blog](https://dimsumwarriors.com/blog) — `en`, 3,861 tokens, 3 env hits — keywords: `natural`×2, `water`×1

## Env-word breakdown (matched, in original language)

- `environment-friendly` × 2
- `natural` × 2
- `air` × 1
- `water` × 1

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
