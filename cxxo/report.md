# Word Count Report: https://cxxo.kalaari.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 37,953
- **env_word_count:** 46
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://cxxo.kalaari.com/](https://cxxo.kalaari.com/)

## Sources cited (pages crawled)

1. [https://cxxo.kalaari.com/](https://cxxo.kalaari.com/) — `en`, 3,127 tokens, 0 env hits
2. [https://cxxo.kalaari.com/no-ceiling-summit-2025](https://cxxo.kalaari.com/no-ceiling-summit-2025) — `en`, 3,083 tokens, 0 env hits
3. [https://cxxo.kalaari.com/cxxo-news](https://cxxo.kalaari.com/cxxo-news) — `en`, 3,872 tokens, 8 env hits — keywords: `sustainable`×4, `climate`×2, `sustainability`×1, `pollution`×1
4. [https://cxxo.kalaari.com/no-ceiling-summit-2023](https://cxxo.kalaari.com/no-ceiling-summit-2023) — `en`, 2,836 tokens, 0 env hits
5. [https://cxxo.kalaari.com/fundraising-insights](https://cxxo.kalaari.com/fundraising-insights) — `en`, 1,780 tokens, 0 env hits
6. [https://cxxo.kalaari.com/marketing-from-scratch](https://cxxo.kalaari.com/marketing-from-scratch) — `en`, 1,804 tokens, 0 env hits
7. [https://cxxo.kalaari.com/what-founders-taught-us-about-marketing](https://cxxo.kalaari.com/what-founders-taught-us-about-marketing) — `en`, 17 tokens, 0 env hits
8. [https://cxxo.kalaari.com/reports](https://cxxo.kalaari.com/reports) — `en`, 1,777 tokens, 0 env hits
9. [https://cxxo.kalaari.com/wired-for-impact-women-in-ind-ai-report](https://cxxo.kalaari.com/wired-for-impact-women-in-ind-ai-report) — `en`, 1,853 tokens, 0 env hits
10. [https://cxxo.kalaari.com/the-%E2%82%B94-problem-a-cxxo-report](https://cxxo.kalaari.com/the-%E2%82%B94-problem-a-cxxo-report) — `en`, 1,816 tokens, 1 env hits — keywords: `climate`×1
11. [https://cxxo.kalaari.com/no-ceiling-summit-2024](https://cxxo.kalaari.com/no-ceiling-summit-2024) — `en`, 3,092 tokens, 1 env hits — keywords: `energy`×1
12. [https://cxxo.kalaari.com/buildit](https://cxxo.kalaari.com/buildit) — `en`, 6,901 tokens, 32 env hits — keywords: `sustainable`×15, `climate`×3, `sustainability`×2, `natural`×2, `environment`×2, `environmental`×2, `conservation`×1, `environmentally`×1, `preservative-free`×1, `energy`×1, `waste`×1, `environments`×1
13. [https://cxxo.kalaari.com/events](https://cxxo.kalaari.com/events) — `en`, 2,363 tokens, 3 env hits — keywords: `energy`×3
14. [https://cxxo.kalaari.com/no-ceiling-stories](https://cxxo.kalaari.com/no-ceiling-stories) — `en`, 1,798 tokens, 0 env hits
15. [https://cxxo.kalaari.com/portfolio](https://cxxo.kalaari.com/portfolio) — `en`, 1,834 tokens, 1 env hits — keywords: `climate`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 19
- `climate` × 7
- `energy` × 5
- `sustainability` × 3
- `natural` × 2
- `environment` × 2
- `environmental` × 2
- `pollution` × 1
- `conservation` × 1
- `environmentally` × 1
- `preservative-free` × 1
- `waste` × 1
- `environments` × 1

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
