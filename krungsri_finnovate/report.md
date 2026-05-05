# Word Count Report: https://www.krungsrifinnovate.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, th (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,880
- **env_word_count:** 29
- **env_orientation_raw:** 0.42%

## Multi-language alternates declared by site

- `en` → [https://www.krungsrifinnovate.com/en/home](https://www.krungsrifinnovate.com/en/home)
- `th` → [https://www.krungsrifinnovate.com/th/home](https://www.krungsrifinnovate.com/th/home)

## Sources cited (pages crawled)

1. [https://krungsrifinnovate.com/en](https://krungsrifinnovate.com/en) — `en`, 813 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://krungsrifinnovate.com/en/who-we-are](https://krungsrifinnovate.com/en/who-we-are) — `en`, 761 tokens, 13 env hits — keywords: `sustainability`×7, `sustainable`×4, `environmental`×2
3. [https://krungsrifinnovate.com/en/news-blogs](https://krungsrifinnovate.com/en/news-blogs) — `en`, 362 tokens, 0 env hits
4. [https://krungsrifinnovate.com/en/investment](https://krungsrifinnovate.com/en/investment) — `en`, 728 tokens, 3 env hits — keywords: `environmental`×1, `sustainable`×1, `climate`×1
5. [https://krungsrifinnovate.com/en/accelerator](https://krungsrifinnovate.com/en/accelerator) — `en`, 1,064 tokens, 2 env hits — keywords: `sustainable`×2
6. [https://krungsrifinnovate.com/en/news-blogs/krungsri-finnovate-gears-up-for-global-venture-capital,](https://krungsrifinnovate.com/en/news-blogs/krungsri-finnovate-gears-up-for-global-venture-capital,) — `en`, 925 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
7. [https://krungsrifinnovate.com/en/news-blogs/krungsri-finnovate-invests-in-ai-workflow-automation-leader-fileai”](https://krungsrifinnovate.com/en/news-blogs/krungsri-finnovate-invests-in-ai-workflow-automation-leader-fileai”) — `en`, 925 tokens, 0 env hits
8. [https://krungsrifinnovate.com/en/strategic-partnership](https://krungsrifinnovate.com/en/strategic-partnership) — `en`, 459 tokens, 1 env hits — keywords: `climate`×1
9. [https://krungsrifinnovate.com/th/who-we-are/recognitions](https://krungsrifinnovate.com/th/who-we-are/recognitions) — `th`, 31 tokens, 0 env hits
10. [https://krungsrifinnovate.com/th/who-we-are](https://krungsrifinnovate.com/th/who-we-are) — `th`, 192 tokens, 5 env hits — keywords: `sustainability`×4, `environmental`×1
11. [https://krungsrifinnovate.com/th/who-we-are/\](https://krungsrifinnovate.com/th/who-we-are/\) — `en`, 21 tokens, 0 env hits
12. [https://krungsrifinnovate.com/th/404](https://krungsrifinnovate.com/th/404) — `en`, 21 tokens, 0 env hits
13. [https://krungsrifinnovate.com/th/accelerator](https://krungsrifinnovate.com/th/accelerator) — `th`, 376 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://krungsrifinnovate.com/th/alumni-startups](https://krungsrifinnovate.com/th/alumni-startups) — `th`, 40 tokens, 0 env hits
15. [https://krungsrifinnovate.com/th/home](https://krungsrifinnovate.com/th/home) — `th`, 162 tokens, 1 env hits — keywords: `environmental`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 12
- `sustainable` × 10
- `environmental` × 5
- `climate` × 2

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
