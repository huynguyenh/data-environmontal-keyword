# Word Count Report: https://www.aiquris.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, de (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,544
- **env_word_count:** 28
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://aiquris.com/](https://aiquris.com/)
- `de` → [https://aiquris.com/de/](https://aiquris.com/de/)

## Sources cited (pages crawled)

1. [https://aiquris.com/](https://aiquris.com/) — `en`, 1,776 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://aiquris.com/impact-plus](https://aiquris.com/impact-plus) — `en`, 464 tokens, 0 env hits
3. [https://aiquris.com/about-us](https://aiquris.com/about-us) — `en`, 1,135 tokens, 4 env hits — keywords: `environments`×3, `sustainable`×1
4. [https://aiquris.com/the-6-pillars-of-ai-risk-management-future-proofing-responsible-ai](https://aiquris.com/the-6-pillars-of-ai-risk-management-future-proofing-responsible-ai) — `en`, 1,066 tokens, 12 env hits — keywords: `sustainability`×6, `environmental`×3, `erode`×1, `waste`×1, `energy`×1
5. [https://aiquris.com/de/responsible-ai](https://aiquris.com/de/responsible-ai) — `de`, 1,038 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://aiquris.com/de/impact-plus-de](https://aiquris.com/de/impact-plus-de) — `de`, 415 tokens, 0 env hits
7. [https://aiquris.com/impact-plus-2](https://aiquris.com/impact-plus-2) — `en`, 735 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
8. [https://aiquris.com/training/ai-use-case-assessment-training](https://aiquris.com/training/ai-use-case-assessment-training) — `en`, 536 tokens, 0 env hits
9. [https://aiquris.com/training/ai-data-leadership](https://aiquris.com/training/ai-data-leadership) — `en`, 1,000 tokens, 2 env hits — keywords: `pollute`×1, `environment`×1
10. [https://aiquris.com/knowledge-hub/blogs](https://aiquris.com/knowledge-hub/blogs) — `en`, 629 tokens, 0 env hits
11. [https://aiquris.com/newsletter](https://aiquris.com/newsletter) — `en`, 378 tokens, 0 env hits
12. [https://aiquris.com/risk-plus](https://aiquris.com/risk-plus) — `en`, 1,460 tokens, 2 env hits — keywords: `sustainability`×2
13. [https://aiquris.com/whitepaperfrom-rules-to-reality-the-shift-from-governance-to-ai-assurance](https://aiquris.com/whitepaperfrom-rules-to-reality-the-shift-from-governance-to-ai-assurance) — `en`, 595 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://aiquris.com/training](https://aiquris.com/training) — `en`, 705 tokens, 1 env hits — keywords: `environments`×1
15. [https://aiquris.com/training/iso-42001-practical-implementation-programme](https://aiquris.com/training/iso-42001-practical-implementation-programme) — `en`, 612 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 13
- `environments` × 4
- `environmental` × 3
- `environment` × 3
- `sustainable` × 1
- `erode` × 1
- `waste` × 1
- `energy` × 1
- `pollute` × 1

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
