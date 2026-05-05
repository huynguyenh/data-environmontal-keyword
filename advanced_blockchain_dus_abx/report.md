# Word Count Report: https://www.advancedblockchain.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en, de (primary: `en`)
- **translated:** 0
- **total_word_count:** 29,313
- **env_word_count:** 47
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://www.advancedblockchain.com](https://www.advancedblockchain.com)
- `de` → [https://de.advancedblockchain.com](https://de.advancedblockchain.com)

## Sources cited (pages crawled)

1. [https://advancedblockchain.com/](https://advancedblockchain.com/) — `en`, 722 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://advancedblockchain.com/about-us](https://advancedblockchain.com/about-us) — `en`, 1,492 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://advancedblockchain.com/de/about-us](https://advancedblockchain.com/de/about-us) — `de`, 1,451 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://advancedblockchain.com/blogs](https://advancedblockchain.com/blogs) — `en`, 12,813 tokens, 21 env hits — keywords: `environment`×14, `sustainable`×7
5. [https://advancedblockchain.com/an-labs](https://advancedblockchain.com/an-labs) — `?`, 0 tokens, 0 env hits
6. [https://advancedblockchain.com/ab-research](https://advancedblockchain.com/ab-research) — `en`, 386 tokens, 0 env hits
7. [https://advancedblockchain.com/investor-relations-old](https://advancedblockchain.com/investor-relations-old) — `?`, 0 tokens, 0 env hits
8. [https://advancedblockchain.com/portfolio](https://advancedblockchain.com/portfolio) — `en`, 3,514 tokens, 16 env hits — keywords: `energy`×4, `sustainability`×3, `sustainable`×2, `climate`×2, `carbon`×2, `pollution`×1, `environmental`×1, `environment`×1
9. [https://advancedblockchain.com/de](https://advancedblockchain.com/de) — `de`, 765 tokens, 0 env hits
10. [https://advancedblockchain.com/process](https://advancedblockchain.com/process) — `?`, 0 tokens, 0 env hits
11. [https://advancedblockchain.com/investor-relations](https://advancedblockchain.com/investor-relations) — `en`, 1,406 tokens, 0 env hits
12. [https://advancedblockchain.com/blogs/ecosystem-update-march-2026](https://advancedblockchain.com/blogs/ecosystem-update-march-2026) — `en`, 2,508 tokens, 4 env hits — keywords: `environment`×3, `preserve`×1
13. [https://advancedblockchain.com/ab-labs](https://advancedblockchain.com/ab-labs) — `en`, 587 tokens, 0 env hits
14. [https://advancedblockchain.com/blogs/ecosystem-update-april-2026](https://advancedblockchain.com/blogs/ecosystem-update-april-2026) — `en`, 2,445 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
15. [https://advancedblockchain.com/impressum](https://advancedblockchain.com/impressum) — `en`, 1,224 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 19
- `sustainable` × 14
- `energy` × 4
- `sustainability` × 3
- `climate` × 2
- `carbon` × 2
- `pollution` × 1
- `environmental` × 1
- `preserve` × 1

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
