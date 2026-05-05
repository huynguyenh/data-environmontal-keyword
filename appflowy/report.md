# Word Count Report: https://appflowy.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,468
- **env_word_count:** 11
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://appflowy.com/](https://appflowy.com/)

## Sources cited (pages crawled)

1. [https://appflowy.com/](https://appflowy.com/) — `en`, 526 tokens, 0 env hits
2. [https://appflowy.com/about](https://appflowy.com/about) — `en`, 457 tokens, 0 env hits
3. [https://appflowy.com/app](https://appflowy.com/app) — `pl`, 1 tokens, 0 env hits
4. [https://appflowy.com/what-is-new](https://appflowy.com/what-is-new) — `en`, 3,773 tokens, 8 env hits — keywords: `preserving`×3, `preserved`×2, `natural`×2, `environment`×1
5. [https://appflowy.com/subscribe-newsletter](https://appflowy.com/subscribe-newsletter) — `en`, 73 tokens, 0 env hits
6. [https://appflowy.com/blog](https://appflowy.com/blog) — `en`, 3,876 tokens, 3 env hits — keywords: `natural`×2, `wasting`×1
7. [https://appflowy.com/compare/notion-vs-appflowy](https://appflowy.com/compare/notion-vs-appflowy) — `en`, 169 tokens, 0 env hits
8. [https://appflowy.com/templates](https://appflowy.com/templates) — `en`, 1,014 tokens, 0 env hits
9. [https://appflowy.com/appflowy-blocks](https://appflowy.com/appflowy-blocks) — `en`, 114 tokens, 0 env hits
10. [https://appflowy.com/download](https://appflowy.com/download) — `en`, 102 tokens, 0 env hits
11. [https://appflowy.com/pricing](https://appflowy.com/pricing) — `en`, 614 tokens, 0 env hits
12. [https://appflowy.com/join](https://appflowy.com/join) — `en`, 170 tokens, 0 env hits
13. [https://appflowy.com/templates/product-design](https://appflowy.com/templates/product-design) — `en`, 149 tokens, 0 env hits
14. [https://appflowy.com/templates/product-design/bb4839d1-5379-4947-8cf2-12fa3a7a69a6](https://appflowy.com/templates/product-design/bb4839d1-5379-4947-8cf2-12fa3a7a69a6) — `en`, 426 tokens, 0 env hits
15. [https://appflowy.com/5fca8c8a-8126-428e-bb5e-0efeef22ab56/review-product-roadmap](https://appflowy.com/5fca8c8a-8126-428e-bb5e-0efeef22ab56/review-product-roadmap) — `en`, 4 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `preserving` × 3
- `preserved` × 2
- `environment` × 1
- `wasting` × 1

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
