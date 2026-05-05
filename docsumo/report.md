# Word Count Report: https://www.docsumo.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,218
- **env_word_count:** 42
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://www.docsumo.com](https://www.docsumo.com)

## Sources cited (pages crawled)

1. [https://docsumo.com/](https://docsumo.com/) — `en`, 1,115 tokens, 1 env hits — keywords: `environments`×1
2. [https://docsumo.com/about](https://docsumo.com/about) — `en`, 742 tokens, 0 env hits
3. [https://docsumo.com/solutions/documents/bill-of-lading](https://docsumo.com/solutions/documents/bill-of-lading) — `en`, 787 tokens, 0 env hits
4. [https://docsumo.com/solutions/document-automation-software](https://docsumo.com/solutions/document-automation-software) — `en`, 4,871 tokens, 15 env hits — keywords: `natural`×4, `carbon`×4, `energy`×3, `preserving`×2, `emissions`×1, `environments`×1
5. [https://docsumo.com/solutions/documents/bank-checks](https://docsumo.com/solutions/documents/bank-checks) — `en`, 764 tokens, 0 env hits
6. [https://docsumo.com/solutions/use-cases/check-deposit-operations](https://docsumo.com/solutions/use-cases/check-deposit-operations) — `en`, 717 tokens, 0 env hits
7. [https://docsumo.com/solutions/ocr-software](https://docsumo.com/solutions/ocr-software) — `en`, 3,428 tokens, 11 env hits — keywords: `energy`×4, `natural`×3, `preserving`×2, `emission`×2
8. [https://docsumo.com/platform/features/document-classification](https://docsumo.com/platform/features/document-classification) — `en`, 1,035 tokens, 2 env hits — keywords: `water`×1, `carbon`×1
9. [https://docsumo.com/platform/features/data-validation](https://docsumo.com/platform/features/data-validation) — `en`, 881 tokens, 2 env hits — keywords: `water`×1, `carbon`×1
10. [https://docsumo.com/solutions/documents/bank-statements](https://docsumo.com/solutions/documents/bank-statements) — `en`, 773 tokens, 0 env hits
11. [https://docsumo.com/platform/capabilities/document-preprocessing](https://docsumo.com/platform/capabilities/document-preprocessing) — `en`, 716 tokens, 2 env hits — keywords: `water`×1, `carbon`×1
12. [https://docsumo.com/solutions](https://docsumo.com/solutions) — `en`, 925 tokens, 5 env hits — keywords: `energy`×5
13. [https://docsumo.com/solutions/use-cases/insurance-tracking](https://docsumo.com/solutions/use-cases/insurance-tracking) — `en`, 908 tokens, 0 env hits
14. [https://docsumo.com/platform/features/touchless-processing](https://docsumo.com/platform/features/touchless-processing) — `en`, 902 tokens, 2 env hits — keywords: `water`×1, `carbon`×1
15. [https://docsumo.com/platform/capabilities/document-analysis](https://docsumo.com/platform/capabilities/document-analysis) — `en`, 654 tokens, 2 env hits — keywords: `water`×1, `carbon`×1

## Env-word breakdown (matched, in original language)

- `energy` × 12
- `carbon` × 9
- `natural` × 7
- `water` × 5
- `preserving` × 4
- `environments` × 2
- `emission` × 2
- `emissions` × 1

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
