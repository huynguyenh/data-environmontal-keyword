# Word Count Report: https://www.tr-capital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 31,185
- **env_word_count:** 12
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://tr-capital.com/main.php?lang=en](https://tr-capital.com/main.php?lang=en)

## Sources cited (pages crawled)

1. [https://tr-capital.com/main.php?lang=en](https://tr-capital.com/main.php?lang=en) — `en`, 2,178 tokens, 1 env hits — keywords: `salvage`×1
2. [https://tr-capital.com/aboutus.php?lang=en](https://tr-capital.com/aboutus.php?lang=en) — `en`, 825 tokens, 0 env hits
3. [https://tr-capital.com/aboutus.php](https://tr-capital.com/aboutus.php) — `?`, 0 tokens, 0 env hits
4. [https://tr-capital.com/aboutus.php?lang=cn](https://tr-capital.com/aboutus.php?lang=cn) — `en`, 628 tokens, 0 env hits
5. [https://tr-capital.com/main.php?lang=cn](https://tr-capital.com/main.php?lang=cn) — `en`, 1,049 tokens, 0 env hits
6. [https://tr-capital.com/tracademy.php?lang=en](https://tr-capital.com/tracademy.php?lang=en) — `en`, 1,228 tokens, 0 env hits
7. [https://tr-capital.com/index.php](https://tr-capital.com/index.php) — `en`, 2,178 tokens, 1 env hits — keywords: `salvage`×1
8. [https://tr-capital.com/insights.php?lang=en](https://tr-capital.com/insights.php?lang=en) — `en`, 1,392 tokens, 0 env hits
9. [https://tr-capital.com/team.php?lang=en](https://tr-capital.com/team.php?lang=en) — `en`, 6,395 tokens, 0 env hits
10. [https://tr-capital.com/investments.php?lang=en](https://tr-capital.com/investments.php?lang=en) — `en`, 1,986 tokens, 1 env hits — keywords: `salvage`×1
11. [https://tr-capital.com/invstrategy.php?lang=en](https://tr-capital.com/invstrategy.php?lang=en) — `en`, 926 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://tr-capital.com/news.php?lang=en](https://tr-capital.com/news.php?lang=en) — `en`, 10,222 tokens, 7 env hits — keywords: `salvage`×3, `environment`×2, `sustainable`×1, `climate`×1
13. [https://tr-capital.com/](https://tr-capital.com/) — `en`, 2,178 tokens, 1 env hits — keywords: `salvage`×1
14. [https://tr-capital.com/invstrategy.php](https://tr-capital.com/invstrategy.php) — `?`, 0 tokens, 0 env hits
15. [https://tr-capital.com/investments.php](https://tr-capital.com/investments.php) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `salvage` × 7
- `sustainable` × 2
- `environment` × 2
- `climate` × 1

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
