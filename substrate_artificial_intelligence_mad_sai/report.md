# Word Count Report: https://www.substrate.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, es (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,249
- **env_word_count:** 77
- **env_orientation_raw:** 0.63%

## Multi-language alternates declared by site

- `en` → [https://substrate.ai/](https://substrate.ai/)
- `es` → [https://substrate.ai/es/](https://substrate.ai/es/)

## Sources cited (pages crawled)

1. [https://substrate.ai/](https://substrate.ai/) — `en`, 809 tokens, 6 env hits — keywords: `environments`×2, `sustainable`×2, `environment`×1, `energy`×1
2. [https://substrate.ai/solutions/solution-enterprises](https://substrate.ai/solutions/solution-enterprises) — `en`, 735 tokens, 3 env hits — keywords: `environments`×2, `sustainable`×1
3. [https://substrate.ai/services](https://substrate.ai/services) — `en`, 631 tokens, 2 env hits — keywords: `environments`×1, `sustainable`×1
4. [https://substrate.ai/solutions/solution-partnership](https://substrate.ai/solutions/solution-partnership) — `en`, 1,046 tokens, 11 env hits — keywords: `environments`×10, `sustainable`×1
5. [https://substrate.ai/solutions/solution-startups](https://substrate.ai/solutions/solution-startups) — `en`, 745 tokens, 2 env hits — keywords: `environments`×1, `sustainable`×1
6. [https://substrate.ai/industries-use-cases](https://substrate.ai/industries-use-cases) — `en`, 951 tokens, 13 env hits — keywords: `energy`×3, `environments`×2, `water`×2, `waste`×1, `sustainability`×1, `climate`×1, `carbon`×1, `emissions`×1, `sustainable`×1
7. [https://substrate.ai/solutions/solution-universities](https://substrate.ai/solutions/solution-universities) — `en`, 746 tokens, 9 env hits — keywords: `environments`×7, `environmental`×1, `sustainable`×1
8. [https://substrate.ai/solutions/solution-government](https://substrate.ai/solutions/solution-government) — `en`, 860 tokens, 12 env hits — keywords: `environments`×3, `energy`×2, `sustainable`×2, `carbon`×2, `emissions`×2, `sustainability`×1
9. [https://substrate.ai/solutions](https://substrate.ai/solutions) — `en`, 789 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://substrate.ai/serenity-star](https://substrate.ai/serenity-star) — `en`, 679 tokens, 2 env hits — keywords: `environments`×1, `sustainable`×1
11. [https://substrate.ai/es/politica-de-privacidad](https://substrate.ai/es/politica-de-privacidad) — `es`, 1,254 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://substrate.ai/blog](https://substrate.ai/blog) — `en`, 786 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://substrate.ai/es](https://substrate.ai/es) — `es`, 972 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://substrate.ai/ai-factories](https://substrate.ai/ai-factories) — `en`, 788 tokens, 12 env hits — keywords: `environments`×4, `sustainable`×2, `carbon`×2, `emissions`×2, `sustainability`×1, `energy`×1
15. [https://substrate.ai/investors](https://substrate.ai/investors) — `en`, 458 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `environments` × 33
- `sustainable` × 18
- `energy` × 7
- `carbon` × 5
- `emissions` × 5
- `sustainability` × 3
- `water` × 2
- `environment` × 1
- `waste` × 1
- `climate` × 1
- `environmental` × 1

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
