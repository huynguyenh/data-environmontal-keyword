# Word Count Report: https://www.hkstp.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,138
- **env_word_count:** 61
- **env_orientation_raw:** 0.85%

## Multi-language alternates declared by site

- `en` → [https://www.hkstp.org/en/](https://www.hkstp.org/en/)
- `zh` → [https://www.hkstp.org/zh-hk/](https://www.hkstp.org/zh-hk/)

## Sources cited (pages crawled)

1. [https://hkstp.org/](https://hkstp.org/) — `en`, 506 tokens, 0 env hits
2. [https://hkstp.org/en/about-us/our-management](https://hkstp.org/en/about-us/our-management) — `en`, 511 tokens, 2 env hits — keywords: `energy`×2
3. [https://hkstp.org/en/independent-commission-against-corruption](https://hkstp.org/en/independent-commission-against-corruption) — `en`, 198 tokens, 0 env hits
4. [https://hkstp.org/en/about-us/sustainability](https://hkstp.org/en/about-us/sustainability) — `en`, 442 tokens, 28 env hits — keywords: `emissions`×15, `sustainability`×4, `climate`×3, `carbon`×2, `waste`×2, `sustainable`×1, `energy`×1
5. [https://hkstp.org/en/park-life/pet-friendly-environment](https://hkstp.org/en/park-life/pet-friendly-environment) — `en`, 295 tokens, 1 env hits — keywords: `environment`×1
6. [https://hkstp.org/en/about-us/hkstp-i-t-powerhouse/powerhouse-talk](https://hkstp.org/en/about-us/hkstp-i-t-powerhouse/powerhouse-talk) — `en`, 272 tokens, 0 env hits
7. [https://hkstp.org/en/about-us](https://hkstp.org/en/about-us) — `en`, 889 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://hkstp.org/en/about-us/gallery](https://hkstp.org/en/about-us/gallery) — `en`, 71 tokens, 0 env hits
9. [https://hkstp.org/en/about-us/hkstp-foundation](https://hkstp.org/en/about-us/hkstp-foundation) — `en`, 368 tokens, 3 env hits — keywords: `climate`×2, `sustainability`×1
10. [https://hkstp.org/en/about-us/keepup](https://hkstp.org/en/about-us/keepup) — `en`, 935 tokens, 14 env hits — keywords: `solar`×2, `waste`×2, `energy`×2, `sustainable`×2, `climate`×1, `waters`×1, `recycled`×1, `emissions`×1, `sustainability`×1, `environmentally`×1
11. [https://hkstp.org/en/about-us/the-board-committees](https://hkstp.org/en/about-us/the-board-committees) — `en`, 1,168 tokens, 0 env hits
12. [https://hkstp.org/en/about-us/hkstp-i-t-powerhouse](https://hkstp.org/en/about-us/hkstp-i-t-powerhouse) — `en`, 485 tokens, 0 env hits
13. [https://hkstp.org/en/about-us/our-achievement](https://hkstp.org/en/about-us/our-achievement) — `en`, 168 tokens, 0 env hits
14. [https://hkstp.org/en/about-us/innopole](https://hkstp.org/en/about-us/innopole) — `en`, 555 tokens, 5 env hits — keywords: `sustainable`×3, `energy`×2
15. [https://hkstp.org/en/park-life/news-and-events/events/international-built-environment-week-2024](https://hkstp.org/en/park-life/news-and-events/events/international-built-environment-week-2024) — `en`, 275 tokens, 7 env hits — keywords: `environment`×7

## Env-word breakdown (matched, in original language)

- `emissions` × 16
- `environment` × 8
- `energy` × 7
- `sustainable` × 7
- `sustainability` × 6
- `climate` × 6
- `waste` × 4
- `carbon` × 2
- `solar` × 2
- `waters` × 1
- `recycled` × 1
- `environmentally` × 1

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
