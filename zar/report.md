# Word Count Report: https://www.zar.app

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,426
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://zar.app/](https://zar.app/)

## Sources cited (pages crawled)

1. [https://zar.app/](https://zar.app/) — `en`, 427 tokens, 0 env hits
2. [https://zar.app/save-spend/remittance](https://zar.app/save-spend/remittance) — `en`, 336 tokens, 0 env hits
3. [https://zar.app/save-spend/freelancer](https://zar.app/save-spend/freelancer) — `en`, 585 tokens, 0 env hits
4. [https://zar.app/download](https://zar.app/download) — `en`, 37 tokens, 0 env hits
5. [https://zar.app/ambassadors](https://zar.app/ambassadors) — `en`, 314 tokens, 0 env hits
6. [https://zar.app/save-spend](https://zar.app/save-spend) — `en`, 448 tokens, 0 env hits
7. [https://zar.app/blog](https://zar.app/blog) — `en`, 79 tokens, 0 env hits
8. [https://zar.app/merchants](https://zar.app/merchants) — `en`, 318 tokens, 0 env hits
9. [https://zar.app/atif-giveaway](https://zar.app/atif-giveaway) — `en`, 420 tokens, 0 env hits
10. [https://zar.app/atif-in-app-giveaway](https://zar.app/atif-in-app-giveaway) — `en`, 325 tokens, 0 env hits
11. [https://zar.app/get-started](https://zar.app/get-started) — `en`, 36 tokens, 0 env hits
12. [https://zar.app/blog/agents-as-teammate](https://zar.app/blog/agents-as-teammate) — `en`, 2,299 tokens, 1 env hits — keywords: `energy`×1
13. [https://zar.app/blog/thinking-before-doing](https://zar.app/blog/thinking-before-doing) — `en`, 452 tokens, 0 env hits
14. [https://zar.app/blog/zar-raises-12-9m-to-bring-rock-solid-dollars-to-the-global-south](https://zar.app/blog/zar-raises-12-9m-to-bring-rock-solid-dollars-to-the-global-south) — `en`, 350 tokens, 1 env hits — keywords: `erode`×1

## Env-word breakdown (matched, in original language)

- `energy` × 1
- `erode` × 1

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
