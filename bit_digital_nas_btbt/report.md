# Word Count Report: https://www.bit-digital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,590
- **env_word_count:** 7
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://bit-digital.com/](https://bit-digital.com/)

## Sources cited (pages crawled)

1. [https://bit-digital.com/](https://bit-digital.com/) — `en`, 872 tokens, 0 env hits
2. [https://bit-digital.com/about-us](https://bit-digital.com/about-us) — `en`, 1,102 tokens, 6 env hits — keywords: `preserve`×3, `energy-efficiency`×1, `energy`×1, `environmental`×1
3. [https://bit-digital.com/press-releases/bit-digital-inc-announces-confidential-submission-of-draft-registration-statement-for-proposed-initial-public-offering-of-whitefiber-inc](https://bit-digital.com/press-releases/bit-digital-inc-announces-confidential-submission-of-draft-registration-statement-for-proposed-initial-public-offering-of-whitefiber-inc) — `en`, 97 tokens, 0 env hits
4. [https://bit-digital.com/blog](https://bit-digital.com/blog) — `en`, 242 tokens, 0 env hits
5. [https://bit-digital.com/corporate-governance](https://bit-digital.com/corporate-governance) — `en`, 163 tokens, 0 env hits
6. [https://bit-digital.com/cautionary-note-regarding-forward-looking-statements](https://bit-digital.com/cautionary-note-regarding-forward-looking-statements) — `en`, 523 tokens, 0 env hits
7. [https://bit-digital.com/ethereum](https://bit-digital.com/ethereum) — `en`, 538 tokens, 0 env hits
8. [https://bit-digital.com/pfic-annual-information-statements](https://bit-digital.com/pfic-annual-information-statements) — `en`, 210 tokens, 0 env hits
9. [https://bit-digital.com/analyst-coverage](https://bit-digital.com/analyst-coverage) — `en`, 235 tokens, 0 env hits
10. [https://bit-digital.com/latest-news](https://bit-digital.com/latest-news) — `en`, 212 tokens, 0 env hits
11. [https://bit-digital.com/ethereum/treasury-management](https://bit-digital.com/ethereum/treasury-management) — `en`, 390 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://bit-digital.com/investors](https://bit-digital.com/investors) — `en`, 228 tokens, 0 env hits
13. [https://bit-digital.com/financial-information](https://bit-digital.com/financial-information) — `en`, 285 tokens, 0 env hits
14. [https://bit-digital.com/ethereum/why-ethereum](https://bit-digital.com/ethereum/why-ethereum) — `en`, 404 tokens, 0 env hits
15. [https://bit-digital.com/press-releases/bit-digital-inc-announces-monthly-production-update-for-january-2025](https://bit-digital.com/press-releases/bit-digital-inc-announces-monthly-production-update-for-january-2025) — `en`, 89 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 3
- `energy-efficiency` × 1
- `energy` × 1
- `environmental` × 1
- `sustainability` × 1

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
