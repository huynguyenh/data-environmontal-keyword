# Word Count Report: https://onebit.ventures

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,687
- **env_word_count:** 5
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://onebit.ventures/](https://onebit.ventures/)

## Sources cited (pages crawled)

1. [https://onebit.ventures/](https://onebit.ventures/) — `en`, 632 tokens, 0 env hits
2. [https://onebit.ventures/?blog=announcement](https://onebit.ventures/?blog=announcement) — `en`, 632 tokens, 0 env hits
3. [https://onebit.ventures/?blog=project](https://onebit.ventures/?blog=project) — `en`, 683 tokens, 0 env hits
4. [https://onebit.ventures/blogs/68a69244b84f8fd66c682424](https://onebit.ventures/blogs/68a69244b84f8fd66c682424) — `mixed`, 570 tokens, 1 env hits — keywords: `phát triển bền vững`×1
5. [https://onebit.ventures/?blog=blockchain](https://onebit.ventures/?blog=blockchain) — `en`, 437 tokens, 0 env hits
6. [https://onebit.ventures/profile](https://onebit.ventures/profile) — `en`, 258 tokens, 2 env hits — keywords: `energy`×1, `sustainability`×1
7. [https://onebit.ventures/?blog=investment](https://onebit.ventures/?blog=investment) — `en`, 730 tokens, 0 env hits
8. [https://onebit.ventures/blogs/66da74711103183915192a4a](https://onebit.ventures/blogs/66da74711103183915192a4a) — `en`, 591 tokens, 1 env hits — keywords: `environment`×1
9. [https://onebit.ventures/blogs/671753bf2e4f5a3e28f2227a](https://onebit.ventures/blogs/671753bf2e4f5a3e28f2227a) — `en`, 628 tokens, 0 env hits
10. [https://onebit.ventures/term-conditions](https://onebit.ventures/term-conditions) — `en`, 1,605 tokens, 0 env hits
11. [https://onebit.ventures/blogs/66da76eb1103183915192a4b](https://onebit.ventures/blogs/66da76eb1103183915192a4b) — `en`, 648 tokens, 0 env hits
12. [https://onebit.ventures/apply](https://onebit.ventures/apply) — `en`, 52 tokens, 0 env hits
13. [https://onebit.ventures/blogs](https://onebit.ventures/blogs) — `en`, 651 tokens, 0 env hits
14. [https://onebit.ventures/profiles](https://onebit.ventures/profiles) — `?`, 0 tokens, 0 env hits
15. [https://onebit.ventures/blogs/68a69244b84f8fd66c682424?type=featured](https://onebit.ventures/blogs/68a69244b84f8fd66c682424?type=featured) — `mixed`, 570 tokens, 1 env hits — keywords: `phát triển bền vững`×1

## Env-word breakdown (matched, in original language)

- `phát triển bền vững` × 2
- `energy` × 1
- `sustainability` × 1
- `environment` × 1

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
