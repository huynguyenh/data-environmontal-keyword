# Word Count Report: https://www.brewlander.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,851
- **env_word_count:** 2
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://brewlander.com/](https://brewlander.com/)

## Sources cited (pages crawled)

1. [https://brewlander.com/](https://brewlander.com/) — `en`, 342 tokens, 1 env hits — keywords: `watering`×1
2. [https://brewlander.com/products/brewlander-respect-porter](https://brewlander.com/products/brewlander-respect-porter) — `en`, 165 tokens, 0 env hits
3. [https://brewlander.com/products/xtra-pale-ale](https://brewlander.com/products/xtra-pale-ale) — `en`, 189 tokens, 0 env hits
4. [https://brewlander.com/products/freedom-lager-can-craft-beer-refreshing](https://brewlander.com/products/freedom-lager-can-craft-beer-refreshing) — `en`, 175 tokens, 0 env hits
5. [https://brewlander.com/products/ong-lai-ipa-chinese-new-year-craft-beer-deal](https://brewlander.com/products/ong-lai-ipa-chinese-new-year-craft-beer-deal) — `en`, 251 tokens, 0 env hits
6. [https://brewlander.com/products/inception-ipa](https://brewlander.com/products/inception-ipa) — `en`, 173 tokens, 0 env hits
7. [https://brewlander.com/products/brewlander-session-ipa](https://brewlander.com/products/brewlander-session-ipa) — `en`, 171 tokens, 0 env hits
8. [https://brewlander.com/products/sg-lahger](https://brewlander.com/products/sg-lahger) — `en`, 173 tokens, 0 env hits
9. [https://brewlander.com/products/brewlander-love-wild-ipa](https://brewlander.com/products/brewlander-love-wild-ipa) — `en`, 177 tokens, 0 env hits
10. [https://brewlander.com/products/brewlander-brewery-tour](https://brewlander.com/products/brewlander-brewery-tour) — `?`, 0 tokens, 0 env hits
11. [https://brewlander.com/pages/shop](https://brewlander.com/pages/shop) — `en`, 193 tokens, 0 env hits
12. [https://brewlander.com/collections/all](https://brewlander.com/collections/all) — `en`, 190 tokens, 0 env hits
13. [https://brewlander.com/pages/our-story](https://brewlander.com/pages/our-story) — `en`, 473 tokens, 1 env hits — keywords: `energy`×1
14. [https://brewlander.com/search](https://brewlander.com/search) — `en`, 76 tokens, 0 env hits
15. [https://brewlander.com/pages/team](https://brewlander.com/pages/team) — `en`, 103 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `watering` × 1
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
