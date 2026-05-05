# Word Count Report: https://www.therebalance.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,403
- **env_word_count:** 31
- **env_orientation_raw:** 0.48%

## Multi-language alternates declared by site

- `en` → [https://therebalance.com/](https://therebalance.com/)

## Sources cited (pages crawled)

1. [https://therebalance.com/](https://therebalance.com/) — `en`, 303 tokens, 0 env hits
2. [https://therebalance.com/what-you-need-to-know-about-your-wisdom-teeth](https://therebalance.com/what-you-need-to-know-about-your-wisdom-teeth) — `en`, 626 tokens, 12 env hits — keywords: `environmental`×5, `water`×4, `contaminated`×2, `contamination`×1
3. [https://therebalance.com/know-about-the-signs-of-cavity-formation](https://therebalance.com/know-about-the-signs-of-cavity-formation) — `en`, 624 tokens, 12 env hits — keywords: `environmental`×5, `water`×4, `contaminated`×2, `contamination`×1
4. [https://therebalance.com/diverse-investors-league](https://therebalance.com/diverse-investors-league) — `en`, 295 tokens, 0 env hits
5. [https://therebalance.com/rebalance-angel-community](https://therebalance.com/rebalance-angel-community) — `en`, 707 tokens, 0 env hits
6. [https://therebalance.com/companies](https://therebalance.com/companies) — `en`, 768 tokens, 7 env hits — keywords: `preservatives`×2, `climate`×2, `energy`×1, `carbon`×1, `emissions`×1
7. [https://therebalance.com/rebalance-accelerator](https://therebalance.com/rebalance-accelerator) — `en`, 636 tokens, 0 env hits
8. [https://therebalance.com/people](https://therebalance.com/people) — `en`, 338 tokens, 0 env hits
9. [https://therebalance.com/the-best-places-to-find-artistic-inspiration-online](https://therebalance.com/the-best-places-to-find-artistic-inspiration-online) — `en`, 316 tokens, 0 env hits
10. [https://therebalance.com/20-of-the-best-website-designs-to-inspire-you](https://therebalance.com/20-of-the-best-website-designs-to-inspire-you) — `en`, 336 tokens, 0 env hits
11. [https://therebalance.com/7-step-social-media-marketing-strategy](https://therebalance.com/7-step-social-media-marketing-strategy) — `en`, 315 tokens, 0 env hits
12. [https://therebalance.com/7-creative-ways-to-boost-your-social-media](https://therebalance.com/7-creative-ways-to-boost-your-social-media) — `en`, 317 tokens, 0 env hits
13. [https://therebalance.com/tech-designer-john-does-latest-creation](https://therebalance.com/tech-designer-john-does-latest-creation) — `en`, 387 tokens, 0 env hits
14. [https://therebalance.com/top-6-articles-you-must-read-today-niva](https://therebalance.com/top-6-articles-you-must-read-today-niva) — `en`, 321 tokens, 0 env hits
15. [https://therebalance.com/hello-world](https://therebalance.com/hello-world) — `en`, 114 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 10
- `water` × 8
- `contaminated` × 4
- `contamination` × 2
- `preservatives` × 2
- `climate` × 2
- `energy` × 1
- `carbon` × 1
- `emissions` × 1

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
