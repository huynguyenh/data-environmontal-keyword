# Word Count Report: https://www.mindfulwealth.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,888
- **env_word_count:** 23
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://mindfulwealth.com/](https://mindfulwealth.com/)

## Sources cited (pages crawled)

1. [https://mindfulwealth.com/](https://mindfulwealth.com/) — `en`, 882 tokens, 4 env hits — keywords: `preserve`×2, `environmental`×1, `sustainable`×1
2. [https://mindfulwealth.com/about-us](https://mindfulwealth.com/about-us) — `en`, 894 tokens, 3 env hits — keywords: `environmental`×2, `sustainable`×1
3. [https://mindfulwealth.com/services/fund-management](https://mindfulwealth.com/services/fund-management) — `en`, 437 tokens, 0 env hits
4. [https://mindfulwealth.com/services/tailor-made-services](https://mindfulwealth.com/services/tailor-made-services) — `en`, 637 tokens, 1 env hits — keywords: `preserve`×1
5. [https://mindfulwealth.com/services/wealth-management](https://mindfulwealth.com/services/wealth-management) — `en`, 851 tokens, 0 env hits
6. [https://mindfulwealth.com/services/fund-platform](https://mindfulwealth.com/services/fund-platform) — `en`, 713 tokens, 0 env hits
7. [https://mindfulwealth.com/services](https://mindfulwealth.com/services) — `?`, 0 tokens, 0 env hits
8. [https://mindfulwealth.com/avenida-clo-fund-vcc](https://mindfulwealth.com/avenida-clo-fund-vcc) — `en`, 1,676 tokens, 0 env hits
9. [https://mindfulwealth.com/sunstream-balanced-fund](https://mindfulwealth.com/sunstream-balanced-fund) — `en`, 519 tokens, 0 env hits
10. [https://mindfulwealth.com/avenida-clo-bond-fund](https://mindfulwealth.com/avenida-clo-bond-fund) — `en`, 1,604 tokens, 2 env hits — keywords: `preservation`×2
11. [https://mindfulwealth.com/mindful-smiles](https://mindfulwealth.com/mindful-smiles) — `en`, 2,828 tokens, 13 env hits — keywords: `water`×6, `environment`×2, `natural`×2, `environmental`×2, `sustainable`×1
12. [https://mindfulwealth.com/news](https://mindfulwealth.com/news) — `en`, 584 tokens, 0 env hits
13. [https://mindfulwealth.com/disclosure](https://mindfulwealth.com/disclosure) — `en`, 1,542 tokens, 0 env hits
14. [https://mindfulwealth.com/services/avenida-clo](https://mindfulwealth.com/services/avenida-clo) — `en`, 328 tokens, 0 env hits
15. [https://mindfulwealth.com/hello-world](https://mindfulwealth.com/hello-world) — `en`, 393 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 6
- `environmental` × 5
- `preserve` × 3
- `sustainable` × 3
- `preservation` × 2
- `environment` × 2
- `natural` × 2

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
