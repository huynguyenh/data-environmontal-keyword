# Word Count Report: https://fifthdown.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,377
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://fifthdown.com/](https://fifthdown.com/)

## Sources cited (pages crawled)

1. [https://fifthdown.com/](https://fifthdown.com/) — `en`, 6 tokens, 0 env hits
2. [https://fifthdown.com/about](https://fifthdown.com/about) — `en`, 115 tokens, 0 env hits
3. [https://fifthdown.com/direct-investments](https://fifthdown.com/direct-investments) — `en`, 338 tokens, 0 env hits
4. [https://fifthdown.com/our-team](https://fifthdown.com/our-team) — `en`, 415 tokens, 0 env hits
5. [https://fifthdown.com/paypal-checkout](https://fifthdown.com/paypal-checkout) — `en`, 50 tokens, 0 env hits
6. [https://fifthdown.com/order-confirmation](https://fifthdown.com/order-confirmation) — `en`, 30 tokens, 0 env hits
7. [https://fifthdown.com/board-of-advisors/adam-ross](https://fifthdown.com/board-of-advisors/adam-ross) — `en`, 300 tokens, 0 env hits
8. [https://fifthdown.com/board-of-advisors/anre-williams](https://fifthdown.com/board-of-advisors/anre-williams) — `en`, 263 tokens, 0 env hits
9. [https://fifthdown.com/board-of-advisors/brent-saunders](https://fifthdown.com/board-of-advisors/brent-saunders) — `en`, 307 tokens, 0 env hits
10. [https://fifthdown.com/board-of-advisors/constantine-karides](https://fifthdown.com/board-of-advisors/constantine-karides) — `en`, 302 tokens, 0 env hits
11. [https://fifthdown.com/board-of-advisors/greg-arnold](https://fifthdown.com/board-of-advisors/greg-arnold) — `en`, 354 tokens, 2 env hits — keywords: `energy`×1, `air`×1
12. [https://fifthdown.com/board-of-advisors/richard-rosenblatt](https://fifthdown.com/board-of-advisors/richard-rosenblatt) — `en`, 289 tokens, 0 env hits
13. [https://fifthdown.com/senior-advisors-operating-partners/alex-dermer](https://fifthdown.com/senior-advisors-operating-partners/alex-dermer) — `en`, 317 tokens, 0 env hits
14. [https://fifthdown.com/senior-advisors-operating-partners/anthony-mulrain](https://fifthdown.com/senior-advisors-operating-partners/anthony-mulrain) — `?`, 0 tokens, 0 env hits
15. [https://fifthdown.com/senior-advisors-operating-partners/brian-rowen](https://fifthdown.com/senior-advisors-operating-partners/brian-rowen) — `en`, 291 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1
- `air` × 1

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
