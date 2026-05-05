# Word Count Report: https://betterhr.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, my, si, km, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,069
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://www.betterhr.com/en-pk](https://www.betterhr.com/en-pk)
- `my` → [https://www.betterhr.com/my-mm](https://www.betterhr.com/my-mm)
- `si` → [https://www.betterhr.com/si-lk](https://www.betterhr.com/si-lk)
- `km` → [https://www.betterhr.com/km-kh](https://www.betterhr.com/km-kh)
- `vi` → [https://www.betterhr.com/vi-vn](https://www.betterhr.com/vi-vn)

## Sources cited (pages crawled)

1. [https://betterhr.com/](https://betterhr.com/) — `en`, 1,437 tokens, 1 env hits — keywords: `natural`×1
2. [https://betterhr.com/about-us](https://betterhr.com/about-us) — `en`, 188 tokens, 0 env hits
3. [https://betterhr.com/en-mm/about-us](https://betterhr.com/en-mm/about-us) — `en`, 188 tokens, 0 env hits
4. [https://betterhr.com/my-mm/about-us](https://betterhr.com/my-mm/about-us) — `en`, 188 tokens, 0 env hits
5. [https://betterhr.com/en-lk/about-us](https://betterhr.com/en-lk/about-us) — `en`, 188 tokens, 0 env hits
6. [https://betterhr.com/si-lk/about-us](https://betterhr.com/si-lk/about-us) — `en`, 188 tokens, 0 env hits
7. [https://betterhr.com/en-kh/about-us](https://betterhr.com/en-kh/about-us) — `en`, 188 tokens, 0 env hits
8. [https://betterhr.com/km-kh/about-us](https://betterhr.com/km-kh/about-us) — `en`, 188 tokens, 0 env hits
9. [https://betterhr.com/en-vn/about-us](https://betterhr.com/en-vn/about-us) — `en`, 188 tokens, 0 env hits
10. [https://betterhr.com/vi-vn/about-us](https://betterhr.com/vi-vn/about-us) — `en`, 188 tokens, 0 env hits
11. [https://betterhr.com/en-sg/about-us](https://betterhr.com/en-sg/about-us) — `en`, 188 tokens, 0 env hits
12. [https://betterhr.com/en-th/about-us](https://betterhr.com/en-th/about-us) — `en`, 188 tokens, 0 env hits
13. [https://betterhr.com/en-ph/about-us](https://betterhr.com/en-ph/about-us) — `en`, 188 tokens, 0 env hits
14. [https://betterhr.com/en-id/about-us](https://betterhr.com/en-id/about-us) — `en`, 188 tokens, 0 env hits
15. [https://betterhr.com/en-pk/about-us](https://betterhr.com/en-pk/about-us) — `en`, 188 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1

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
