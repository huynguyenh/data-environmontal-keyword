# Word Count Report: https://www.endowus.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 22,491
- **env_word_count:** 33
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://endowus.com:443/](https://endowus.com:443/)

## Sources cited (pages crawled)

1. [https://endowus.com:443/](https://endowus.com:443/) — `en`, 802 tokens, 0 env hits
2. [https://endowus.com:443/about-us](https://endowus.com:443/about-us) — `en`, 2,503 tokens, 0 env hits
3. [https://endowus.com:443/esg-investing](https://endowus.com:443/esg-investing) — `en`, 2,568 tokens, 19 env hits — keywords: `sustainable`×12, `environmental`×3, `climate`×2, `preservation`×2
4. [https://endowus.com:443/important-notices](https://endowus.com:443/important-notices) — `en`, 168 tokens, 0 env hits
5. [https://endowus.com:443/important-notices/important-information-about-your-right-to-cancel](https://endowus.com:443/important-notices/important-information-about-your-right-to-cancel) — `en`, 98 tokens, 0 env hits
6. [https://endowus.com:443/getting-started](https://endowus.com:443/getting-started) — `en`, 774 tokens, 0 env hits
7. [https://endowus.com:443/how-we-invest](https://endowus.com:443/how-we-invest) — `en`, 2,342 tokens, 5 env hits — keywords: `environmental`×1, `sustainable`×1, `preserving`×1, `preserve`×1, `natural`×1
8. [https://endowus.com:443/team](https://endowus.com:443/team) — `en`, 1,560 tokens, 0 env hits
9. [https://endowus.com:443/vdp](https://endowus.com:443/vdp) — `en`, 931 tokens, 0 env hits
10. [https://endowus.com:443/investment-plan-calculator](https://endowus.com:443/investment-plan-calculator) — `en`, 663 tokens, 0 env hits
11. [https://endowus.com:443/cash-smart](https://endowus.com:443/cash-smart) — `en`, 2,016 tokens, 2 env hits — keywords: `preservation`×2
12. [https://endowus.com:443/institutional-cash-treasury](https://endowus.com:443/institutional-cash-treasury) — `en`, 2,115 tokens, 3 env hits — keywords: `preservation`×2, `preserve`×1
13. [https://endowus.com:443/fund-smart](https://endowus.com:443/fund-smart) — `en`, 2,793 tokens, 3 env hits — keywords: `climate`×3
14. [https://endowus.com:443/private-wealth-management](https://endowus.com:443/private-wealth-management) — `en`, 2,181 tokens, 1 env hits — keywords: `preserving`×1
15. [https://endowus.com:443/pricing](https://endowus.com:443/pricing) — `en`, 977 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 13
- `preservation` × 6
- `climate` × 5
- `environmental` × 4
- `preserving` × 2
- `preserve` × 2
- `natural` × 1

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
