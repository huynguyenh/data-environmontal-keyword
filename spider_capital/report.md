# Word Count Report: https://www.spidercapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,435
- **env_word_count:** 48
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://spidercapital.com/](https://spidercapital.com/)

## Sources cited (pages crawled)

1. [https://spidercapital.com/](https://spidercapital.com/) — `en`, 632 tokens, 2 env hits — keywords: `energy`×1, `water`×1
2. [https://spidercapital.com/about](https://spidercapital.com/about) — `en`, 615 tokens, 0 env hits
3. [https://spidercapital.com/portfolio?industry=Financial Services](https://spidercapital.com/portfolio?industry=Financial Services) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
4. [https://spidercapital.com/portfolio?industry=Transportation](https://spidercapital.com/portfolio?industry=Transportation) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
5. [https://spidercapital.com/portfolio?industry=Government](https://spidercapital.com/portfolio?industry=Government) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
6. [https://spidercapital.com/portfolio?industry=Healthcare](https://spidercapital.com/portfolio?industry=Healthcare) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
7. [https://spidercapital.com/portfolio?status=Current](https://spidercapital.com/portfolio?status=Current) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
8. [https://spidercapital.com/news](https://spidercapital.com/news) — `en`, 258 tokens, 2 env hits — keywords: `water`×1, `waterloo-based`×1
9. [https://spidercapital.com/portfolio?industry=Supply Chain](https://spidercapital.com/portfolio?industry=Supply Chain) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
10. [https://spidercapital.com/portfolio?industry=Mining](https://spidercapital.com/portfolio?industry=Mining) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
11. [https://spidercapital.com/portfolio?industry=Insurance](https://spidercapital.com/portfolio?industry=Insurance) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
12. [https://spidercapital.com/portfolio?industry=Manufacturing](https://spidercapital.com/portfolio?industry=Manufacturing) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
13. [https://spidercapital.com/team](https://spidercapital.com/team) — `en`, 240 tokens, 0 env hits
14. [https://spidercapital.com/portfolio?industry=Construction](https://spidercapital.com/portfolio?industry=Construction) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1
15. [https://spidercapital.com/portfolio?industry=Energy](https://spidercapital.com/portfolio?industry=Energy) — `en`, 1,790 tokens, 4 env hits — keywords: `energy`×2, `air`×1, `water`×1

## Env-word breakdown (matched, in original language)

- `energy` × 23
- `water` × 13
- `air` × 11
- `waterloo-based` × 1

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
