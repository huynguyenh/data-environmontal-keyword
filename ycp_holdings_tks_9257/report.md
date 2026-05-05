# Word Count Report: https://www.ycp.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,496
- **env_word_count:** 37
- **env_orientation_raw:** 0.67%

## Multi-language alternates declared by site

- `en` → [https://ycp.com/](https://ycp.com/)
- `ja` → [https://ycp.com/ja](https://ycp.com/ja)

## Sources cited (pages crawled)

1. [https://ycp.com/](https://ycp.com/) — `en`, 709 tokens, 6 env hits — keywords: `sustainability`×2, `energy`×2, `environment`×1, `natural`×1
2. [https://ycp.com/about/company-information](https://ycp.com/about/company-information) — `en`, 255 tokens, 0 env hits
3. [https://ycp.com/about](https://ycp.com/about) — `en`, 886 tokens, 0 env hits
4. [https://ycp.com/about/leadership](https://ycp.com/about/leadership) — `en`, 452 tokens, 0 env hits
5. [https://ycp.com/about/news-update](https://ycp.com/about/news-update) — `en`, 165 tokens, 0 env hits
6. [https://ycp.com/business/professional-solutions/sustainability-solutions](https://ycp.com/business/professional-solutions/sustainability-solutions) — `en`, 346 tokens, 22 env hits — keywords: `sustainability`×13, `sustainable`×8, `energy`×1
7. [https://ycp.com/about/locations](https://ycp.com/about/locations) — `en`, 1,245 tokens, 3 env hits — keywords: `sustainability`×1, `energy`×1, `natural`×1
8. [https://ycp.com/about/leadership/yuki-ishida](https://ycp.com/about/leadership/yuki-ishida) — `en`, 201 tokens, 0 env hits
9. [https://ycp.com/about/leadership/pilar-dieter](https://ycp.com/about/leadership/pilar-dieter) — `en`, 214 tokens, 0 env hits
10. [https://ycp.com/about/leadership/shingo-kasumoto](https://ycp.com/about/leadership/shingo-kasumoto) — `en`, 131 tokens, 0 env hits
11. [https://ycp.com/about/leadership/manish-chheda](https://ycp.com/about/leadership/manish-chheda) — `en`, 167 tokens, 2 env hits — keywords: `energy`×1, `natural`×1
12. [https://ycp.com/about/leadership/puneet-kaushik](https://ycp.com/about/leadership/puneet-kaushik) — `en`, 118 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://ycp.com/about/leadership/abhisek-mukherjee](https://ycp.com/about/leadership/abhisek-mukherjee) — `en`, 150 tokens, 0 env hits
14. [https://ycp.com/about/leadership/takanori-ono](https://ycp.com/about/leadership/takanori-ono) — `en`, 168 tokens, 0 env hits
15. [https://ycp.com/about/leadership/saurabh-mehta](https://ycp.com/about/leadership/saurabh-mehta) — `en`, 289 tokens, 3 env hits — keywords: `sustainability`×1, `energy`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 18
- `sustainable` × 8
- `energy` × 6
- `natural` × 4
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
