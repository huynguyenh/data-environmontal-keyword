# Word Count Report: https://gobi.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,276
- **env_word_count:** 91
- **env_orientation_raw:** 0.89%

## Multi-language alternates declared by site

- `en` → [https://gobi.vc/](https://gobi.vc/)

## Sources cited (pages crawled)

1. [https://gobi.vc/](https://gobi.vc/) — `en`, 752 tokens, 7 env hits — keywords: `sustainability`×3, `climate`×2, `environments`×2
2. [https://gobi.vc/about](https://gobi.vc/about) — `en`, 1,791 tokens, 10 env hits — keywords: `sustainability`×7, `environments`×1, `environmental`×1, `sustainable`×1
3. [https://gobi.vc/sustainability](https://gobi.vc/sustainability) — `en`, 511 tokens, 26 env hits — keywords: `sustainability`×15, `climate`×4, `sustainable`×2, `environmental`×2, `waste`×1, `emissions`×1, `carbon`×1
4. [https://gobi.vc/portfolio](https://gobi.vc/portfolio) — `en`, 466 tokens, 3 env hits — keywords: `environmental`×1, `climate`×1, `sustainability`×1
5. [https://gobi.vc/awards](https://gobi.vc/awards) — `en`, 402 tokens, 4 env hits — keywords: `sustainability`×3, `environment`×1
6. [https://gobi.vc/investment-disclaimer](https://gobi.vc/investment-disclaimer) — `en`, 2 tokens, 0 env hits
7. [https://gobi.vc/news](https://gobi.vc/news) — `en`, 1,437 tokens, 11 env hits — keywords: `sustainability`×6, `energy`×1, `environmental`×1, `sustainable`×1, `waste`×1, `recycling`×1
8. [https://gobi.vc/team](https://gobi.vc/team) — `en`, 701 tokens, 0 env hits
9. [https://gobi.vc/internship-programme](https://gobi.vc/internship-programme) — `en`, 2 tokens, 0 env hits
10. [https://gobi.vc/portfolio?c969a594_page=2](https://gobi.vc/portfolio?c969a594_page=2) — `en`, 477 tokens, 5 env hits — keywords: `climate`×2, `sustainability`×2, `water`×1
11. [https://gobi.vc/news?c969a594_page=2](https://gobi.vc/news?c969a594_page=2) — `en`, 937 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://gobi.vc/portfolio?c969a594_page=1](https://gobi.vc/portfolio?c969a594_page=1) — `en`, 466 tokens, 3 env hits — keywords: `environmental`×1, `climate`×1, `sustainability`×1
13. [https://gobi.vc/portfolio?c969a594_page=3](https://gobi.vc/portfolio?c969a594_page=3) — `en`, 443 tokens, 6 env hits — keywords: `climate`×2, `sustainability`×2, `sustainable`×1, `recycling`×1
14. [https://gobi.vc/news?c969a594_page=1](https://gobi.vc/news?c969a594_page=1) — `en`, 1,437 tokens, 11 env hits — keywords: `sustainability`×6, `energy`×1, `environmental`×1, `sustainable`×1, `waste`×1, `recycling`×1
15. [https://gobi.vc/portfolio?c969a594_page=4](https://gobi.vc/portfolio?c969a594_page=4) — `en`, 452 tokens, 4 env hits — keywords: `sustainability`×2, `sustainable`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 49
- `climate` × 13
- `environmental` × 7
- `sustainable` × 7
- `environments` × 3
- `waste` × 3
- `recycling` × 3
- `energy` × 2
- `emissions` × 1
- `carbon` × 1
- `environment` × 1
- `water` × 1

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
