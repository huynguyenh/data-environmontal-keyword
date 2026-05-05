# Word Count Report: https://www.nyk.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 5,038
- **env_word_count:** 21
- **env_orientation_raw:** 0.42%

## Multi-language alternates declared by site

- `ja` → [https://nyk.com/](https://nyk.com/)

## Sources cited (pages crawled)

1. [https://nyk.com/](https://nyk.com/) — `pt`, 312 tokens, 0 env hits
2. [https://nyk.com/profile/mission](https://nyk.com/profile/mission) — `pt`, 114 tokens, 0 env hits
3. [https://nyk.com/sustainability/evaluate](https://nyk.com/sustainability/evaluate) — `pt`, 1,580 tokens, 2 env hits — keywords: `environment`×1, `carbon`×1
4. [https://nyk.com/sustainability/social](https://nyk.com/sustainability/social) — `pt`, 425 tokens, 0 env hits
5. [https://nyk.com/sustainability/news](https://nyk.com/sustainability/news) — `pt`, 13 tokens, 0 env hits
6. [https://nyk.com/sustainability/message](https://nyk.com/sustainability/message) — `pt`, 478 tokens, 0 env hits
7. [https://nyk.com/sustainability](https://nyk.com/sustainability) — `pt`, 141 tokens, 1 env hits — keywords: `environment`×1
8. [https://nyk.com/sustainability/contribution](https://nyk.com/sustainability/contribution) — `pt`, 167 tokens, 0 env hits
9. [https://nyk.com/sustainability/report](https://nyk.com/sustainability/report) — `pt`, 196 tokens, 0 env hits
10. [https://nyk.com/sustainability/governance](https://nyk.com/sustainability/governance) — `pt`, 307 tokens, 0 env hits
11. [https://nyk.com/sustainability/concept](https://nyk.com/sustainability/concept) — `pt`, 260 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://nyk.com/sustainability/envi](https://nyk.com/sustainability/envi) — `pt`, 372 tokens, 3 env hits — keywords: `environment`×3
13. [https://nyk.com/english/profile/mission](https://nyk.com/english/profile/mission) — `en`, 126 tokens, 0 env hits
14. [https://nyk.com/english/sustainability/contribution](https://nyk.com/english/sustainability/contribution) — `en`, 188 tokens, 13 env hits — keywords: `sustainability`×4, `environmental`×3, `preservation`×2, `environment`×2, `natural`×1, `conservation`×1
15. [https://nyk.com/english/sustainability/governance](https://nyk.com/english/sustainability/governance) — `en`, 359 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `sustainability` × 5
- `environmental` × 3
- `preservation` × 2
- `carbon` × 1
- `sustainable` × 1
- `natural` × 1
- `conservation` × 1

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
