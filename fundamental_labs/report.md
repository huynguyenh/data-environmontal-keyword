# Word Count Report: https://www.fundamentallabs.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,354
- **env_word_count:** 49
- **env_orientation_raw:** 0.47%

## Multi-language alternates declared by site

- `en` → [https://cth.group/what_we_do/fundamental_labs](https://cth.group/what_we_do/fundamental_labs)

## Sources cited (pages crawled)

1. [https://cth.group/what_we_do/fundamental_labs](https://cth.group/what_we_do/fundamental_labs) — `en`, 3,571 tokens, 5 env hits — keywords: `energy`×2, `environment`×1, `eco-friendly`×1, `preserve`×1
2. [https://cth.group/about_us](https://cth.group/about_us) — `en`, 402 tokens, 2 env hits — keywords: `environment`×2
3. [https://cth.group/esg](https://cth.group/esg) — `en`, 288 tokens, 9 env hits — keywords: `energy`×3, `environmental`×2, `climate`×1, `sustainability`×1, `waste`×1, `environment`×1
4. [https://cth.group/newsroom/announcement](https://cth.group/newsroom/announcement) — `en`, 1,924 tokens, 4 env hits — keywords: `sustainable`×2, `energy`×1, `sustainability`×1
5. [https://cth.group/newsroom/event](https://cth.group/newsroom/event) — `en`, 415 tokens, 2 env hits — keywords: `environmental`×1, `energy`×1
6. [https://cth.group/what_we_do](https://cth.group/what_we_do) — `en`, 199 tokens, 1 env hits — keywords: `preserving`×1
7. [https://cth.group/newsroom/in_the_press](https://cth.group/newsroom/in_the_press) — `en`, 674 tokens, 5 env hits — keywords: `sustainable`×1, `sustainability`×1, `air`×1, `carbon`×1, `environmental`×1
8. [https://cth.group/](https://cth.group/) — `en`, 1,071 tokens, 7 env hits — keywords: `environmental`×2, `energy`×2, `climate`×1, `sustainability`×1, `waste`×1
9. [https://cth.group/our_media/20241105](https://cth.group/our_media/20241105) — `en`, 348 tokens, 1 env hits — keywords: `energy`×1
10. [https://cth.group/our_media/20231211](https://cth.group/our_media/20231211) — `en`, 262 tokens, 0 env hits
11. [https://cth.group/our_media/20230822](https://cth.group/our_media/20230822) — `en`, 74 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://cth.group/our_media/20230516](https://cth.group/our_media/20230516) — `en`, 449 tokens, 9 env hits — keywords: `sustainable`×4, `energy`×4, `environmentally`×1
13. [https://cth.group/our_media/20230412](https://cth.group/our_media/20230412) — `en`, 238 tokens, 2 env hits — keywords: `climate`×1, `sustainable`×1
14. [https://cth.group/our_media/20230131](https://cth.group/our_media/20230131) — `en`, 247 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://cth.group/our_media/20230109](https://cth.group/our_media/20230109) — `en`, 192 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `sustainable` × 10
- `environmental` × 6
- `environment` × 4
- `sustainability` × 4
- `climate` × 3
- `waste` × 2
- `eco-friendly` × 1
- `preserve` × 1
- `preserving` × 1
- `air` × 1
- `carbon` × 1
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
