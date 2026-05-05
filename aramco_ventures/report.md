# Word Count Report: https://aramcoventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,462
- **env_word_count:** 69
- **env_orientation_raw:** 2.80%

## Multi-language alternates declared by site

- `en` → [https://aramcoventures.com/](https://aramcoventures.com/)

## Sources cited (pages crawled)

1. [https://aramcoventures.com/](https://aramcoventures.com/) — `en`, 359 tokens, 9 env hits — keywords: `sustainability`×4, `energy`×3, `emissions`×1, `environmental`×1
2. [https://aramcoventures.com/programs-fund/sustainability-fund](https://aramcoventures.com/programs-fund/sustainability-fund) — `en`, 93 tokens, 13 env hits — keywords: `sustainability`×4, `emissions`×2, `air`×2, `energy`×2, `environmental`×1, `carbon`×1, `water`×1
3. [https://aramcoventures.com/programs-fund/digital-industrial-fund](https://aramcoventures.com/programs-fund/digital-industrial-fund) — `en`, 81 tokens, 0 env hits
4. [https://aramcoventures.com/portfolio](https://aramcoventures.com/portfolio) — `en`, 1,246 tokens, 37 env hits — keywords: `energy`×12, `carbon`×8, `waste`×4, `water`×3, `air`×3, `solar`×2, `emission`×2, `environments`×2, `sustainability`×1
5. [https://aramcoventures.com/all-news](https://aramcoventures.com/all-news) — `en`, 241 tokens, 4 env hits — keywords: `air`×2, `climate`×2
6. [https://aramcoventures.com/our-team](https://aramcoventures.com/our-team) — `en`, 172 tokens, 0 env hits
7. [https://aramcoventures.com/affiliated-programs](https://aramcoventures.com/affiliated-programs) — `en`, 128 tokens, 6 env hits — keywords: `climate`×5, `sustainable`×1
8. [https://aramcoventures.com/aramco-ventures-breakfast-reception-2](https://aramcoventures.com/aramco-ventures-breakfast-reception-2) — `en`, 10 tokens, 0 env hits
9. [https://aramcoventures.com/form](https://aramcoventures.com/form) — `en`, 20 tokens, 0 env hits
10. [https://aramcoventures.com/form/aramco-ventures-breakfast-reception-2](https://aramcoventures.com/form/aramco-ventures-breakfast-reception-2) — `en`, 17 tokens, 0 env hits
11. [https://aramcoventures.com/location/new-york-us](https://aramcoventures.com/location/new-york-us) — `en`, 19 tokens, 0 env hits
12. [https://aramcoventures.com/location/aberdeen-uk](https://aramcoventures.com/location/aberdeen-uk) — `en`, 21 tokens, 0 env hits
13. [https://aramcoventures.com/location/beijing-china](https://aramcoventures.com/location/beijing-china) — `en`, 19 tokens, 0 env hits
14. [https://aramcoventures.com/location/shanghai-china](https://aramcoventures.com/location/shanghai-china) — `en`, 20 tokens, 0 env hits
15. [https://aramcoventures.com/location/boston-us](https://aramcoventures.com/location/boston-us) — `en`, 16 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 17
- `sustainability` × 9
- `carbon` × 9
- `air` × 7
- `climate` × 7
- `water` × 4
- `waste` × 4
- `emissions` × 3
- `environmental` × 2
- `solar` × 2
- `emission` × 2
- `environments` × 2
- `sustainable` × 1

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
