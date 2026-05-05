# Word Count Report: https://interactive.galaxy.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,588
- **env_word_count:** 29
- **env_orientation_raw:** 0.38%

## Multi-language alternates declared by site

- `en` → [https://interactive.galaxy.com/](https://interactive.galaxy.com/)

## Sources cited (pages crawled)

1. [https://interactive.galaxy.com/](https://interactive.galaxy.com/) — `en`, 713 tokens, 5 env hits — keywords: `energy`×5
2. [https://interactive.galaxy.com/media](https://interactive.galaxy.com/media) — `en`, 913 tokens, 7 env hits — keywords: `energy`×5, `erosion`×1, `toxicity`×1
3. [https://interactive.galaxy.com/warnings-about-financial-scams](https://interactive.galaxy.com/warnings-about-financial-scams) — `en`, 863 tokens, 0 env hits
4. [https://interactive.galaxy.com/team](https://interactive.galaxy.com/team) — `en`, 78 tokens, 0 env hits
5. [https://interactive.galaxy.com/thesis](https://interactive.galaxy.com/thesis) — `en`, 222 tokens, 1 env hits — keywords: `energy`×1
6. [https://interactive.galaxy.com/team?member=benjamin-wald](https://interactive.galaxy.com/team?member=benjamin-wald) — `en`, 78 tokens, 0 env hits
7. [https://interactive.galaxy.com/team?member=santiago-diaz](https://interactive.galaxy.com/team?member=santiago-diaz) — `en`, 78 tokens, 0 env hits
8. [https://interactive.galaxy.com/investments](https://interactive.galaxy.com/investments) — `en`, 47 tokens, 0 env hits
9. [https://interactive.galaxy.com/team?member=sam-englebardt](https://interactive.galaxy.com/team?member=sam-englebardt) — `en`, 78 tokens, 0 env hits
10. [https://interactive.galaxy.com/article/ecosystem-spotlight-the-future-investment-initiative](https://interactive.galaxy.com/article/ecosystem-spotlight-the-future-investment-initiative) — `en`, 2,291 tokens, 15 env hits — keywords: `sustainability`×4, `natural`×2, `energy`×2, `environmental`×2, `environments`×2, `energy-efficient`×1, `carbon`×1, `environment`×1
11. [https://interactive.galaxy.com/team?member=mustafa-kamal](https://interactive.galaxy.com/team?member=mustafa-kamal) — `en`, 78 tokens, 0 env hits
12. [https://interactive.galaxy.com/article/in-focus-with-benjamin-wald-welcome-post](https://interactive.galaxy.com/article/in-focus-with-benjamin-wald-welcome-post) — `en`, 557 tokens, 0 env hits
13. [https://interactive.galaxy.com/article/galaxy-interactive-2024-annual-general-meeting](https://interactive.galaxy.com/article/galaxy-interactive-2024-annual-general-meeting) — `en`, 752 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://interactive.galaxy.com/article/in-focus-with-jeff-brown](https://interactive.galaxy.com/article/in-focus-with-jeff-brown) — `en`, 378 tokens, 0 env hits
15. [https://interactive.galaxy.com/article/the-implications-of-ai-in-media-and-content](https://interactive.galaxy.com/article/the-implications-of-ai-in-media-and-content) — `en`, 462 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 13
- `sustainability` × 5
- `natural` × 2
- `environmental` × 2
- `environments` × 2
- `erosion` × 1
- `toxicity` × 1
- `energy-efficient` × 1
- `carbon` × 1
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
