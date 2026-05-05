# Word Count Report: https://www.sucseed-indovation.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,339
- **env_word_count:** 5
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://sucseed-indovation.com/](https://sucseed-indovation.com/)

## Sources cited (pages crawled)

1. [https://sucseed-indovation.com/](https://sucseed-indovation.com/) — `en`, 956 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://sucseed-indovation.com/about-us](https://sucseed-indovation.com/about-us) — `en`, 1,137 tokens, 0 env hits
3. [https://sucseed-indovation.com/invest-with-us](https://sucseed-indovation.com/invest-with-us) — `en`, 780 tokens, 0 env hits
4. [https://sucseed-indovation.com/partner-with-us](https://sucseed-indovation.com/partner-with-us) — `en`, 267 tokens, 0 env hits
5. [https://sucseed-indovation.com/get-funded](https://sucseed-indovation.com/get-funded) — `en`, 766 tokens, 3 env hits — keywords: `sustainable`×3
6. [https://sucseed-indovation.com/portfolio](https://sucseed-indovation.com/portfolio) — `en`, 261 tokens, 0 env hits
7. [https://sucseed-indovation.com/resources](https://sucseed-indovation.com/resources) — `en`, 1,272 tokens, 0 env hits
8. [https://sucseed-indovation.com/growth-fund-drafted](https://sucseed-indovation.com/growth-fund-drafted) — `en`, 343 tokens, 0 env hits
9. [https://sucseed-indovation.com/v1](https://sucseed-indovation.com/v1) — `en`, 445 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://sucseed-indovation.com/blog](https://sucseed-indovation.com/blog) — `en`, 7 tokens, 0 env hits
11. [https://sucseed-indovation.com/blog/beat22](https://sucseed-indovation.com/blog/beat22) — `en`, 33 tokens, 0 env hits
12. [https://sucseed-indovation.com/blog/sitepace](https://sucseed-indovation.com/blog/sitepace) — `en`, 21 tokens, 0 env hits
13. [https://sucseed-indovation.com/blog/dave.ai](https://sucseed-indovation.com/blog/dave.ai) — `en`, 16 tokens, 0 env hits
14. [https://sucseed-indovation.com/blog/fire-ai](https://sucseed-indovation.com/blog/fire-ai) — `en`, 14 tokens, 0 env hits
15. [https://sucseed-indovation.com/blog/stepout](https://sucseed-indovation.com/blog/stepout) — `en`, 21 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 5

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
