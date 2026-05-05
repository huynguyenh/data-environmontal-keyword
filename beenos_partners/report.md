# Word Count Report: https://www.beenos.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 9,487
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `ja` → [https://beenos.com/](https://beenos.com/)

## Sources cited (pages crawled)

1. [https://beenos.com/](https://beenos.com/) — `pt`, 523 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://beenos.com/corporate-information/sustainability](https://beenos.com/corporate-information/sustainability) — `pt`, 881 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://beenos.com/corporate-information/sustainability/environment](https://beenos.com/corporate-information/sustainability/environment) — `pt`, 159 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://beenos.com/corporate-information/sustainability/social](https://beenos.com/corporate-information/sustainability/social) — `pt`, 1,113 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://beenos.com/corporate-information/sustainability/governance](https://beenos.com/corporate-information/sustainability/governance) — `pt`, 456 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://beenos.com/corporate-information/sustainability/esg_data](https://beenos.com/corporate-information/sustainability/esg_data) — `pt`, 611 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://beenos.com/corporate-information/company-profile](https://beenos.com/corporate-information/company-profile) — `mixed`, 1,052 tokens, 0 env hits
8. [https://beenos.com/corporate-information/vision](https://beenos.com/corporate-information/vision) — `pt`, 146 tokens, 0 env hits
9. [https://beenos.com/company-portfolio/company](https://beenos.com/company-portfolio/company) — `pt`, 561 tokens, 0 env hits
10. [https://beenos.com/news-center/press-release/20251030_bns_pr](https://beenos.com/news-center/press-release/20251030_bns_pr) — `pt`, 680 tokens, 0 env hits
11. [https://beenos.com/corporate-information](https://beenos.com/corporate-information) — `pt`, 161 tokens, 0 env hits
12. [https://beenos.com/corporate-information/global-innovation](https://beenos.com/corporate-information/global-innovation) — `pt`, 340 tokens, 0 env hits
13. [https://beenos.com/investors/ir-news/archive](https://beenos.com/investors/ir-news/archive) — `mixed`, 1,772 tokens, 0 env hits
14. [https://beenos.com/techpolicy](https://beenos.com/techpolicy) — `pt`, 943 tokens, 0 env hits
15. [https://beenos.com/sitemap](https://beenos.com/sitemap) — `pt`, 89 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 6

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
