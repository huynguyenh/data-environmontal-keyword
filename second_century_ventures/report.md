# Word Count Report: https://scv.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,535
- **env_word_count:** 25
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://scv.vc/](https://scv.vc/)

## Sources cited (pages crawled)

1. [https://scv.vc/](https://scv.vc/) — `en`, 534 tokens, 0 env hits
2. [https://scv.vc/about](https://scv.vc/about) — `en`, 1,345 tokens, 0 env hits
3. [https://scv.vc/press](https://scv.vc/press) — `en`, 3,400 tokens, 15 env hits — keywords: `environment`×3, `carbon`×3, `emissions`×3, `water`×2, `waste`×1, `sustainability`×1, `air`×1, `energy`×1
4. [https://scv.vc/portfolio](https://scv.vc/portfolio) — `en`, 172 tokens, 0 env hits
5. [https://scv.vc/team](https://scv.vc/team) — `en`, 127 tokens, 0 env hits
6. [https://scv.vc/pitch-us](https://scv.vc/pitch-us) — `en`, 229 tokens, 0 env hits
7. [https://scv.vc/partner-with-us](https://scv.vc/partner-with-us) — `en`, 230 tokens, 0 env hits
8. [https://scv.vc/success-stories](https://scv.vc/success-stories) — `en`, 206 tokens, 0 env hits
9. [https://scv.vc/invest-with-us](https://scv.vc/invest-with-us) — `en`, 205 tokens, 0 env hits
10. [https://scv.vc/approach](https://scv.vc/approach) — `en`, 1,345 tokens, 0 env hits
11. [https://scv.vc/success-stories/rental-beast](https://scv.vc/success-stories/rental-beast) — `en`, 241 tokens, 0 env hits
12. [https://scv.vc/success-stories/proof](https://scv.vc/success-stories/proof) — `en`, 200 tokens, 0 env hits
13. [https://scv.vc/success-stories/box-brownie](https://scv.vc/success-stories/box-brownie) — `en`, 179 tokens, 0 env hits
14. [https://scv.vc/dubai-land-department-second-century-ventures-celebrate-start-of-reach-middle-east](https://scv.vc/dubai-land-department-second-century-ventures-celebrate-start-of-reach-middle-east) — `en`, 1,615 tokens, 1 env hits — keywords: `environment`×1
15. [https://scv.vc/second-century-ventures-announces-7-companies-for-2024-reach-commercial-scale-up-program](https://scv.vc/second-century-ventures-announces-7-companies-for-2024-reach-commercial-scale-up-program) — `en`, 1,507 tokens, 9 env hits — keywords: `carbon`×3, `emissions`×3, `air`×1, `energy`×1, `environment`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 6
- `emissions` × 6
- `environment` × 5
- `water` × 2
- `air` × 2
- `energy` × 2
- `waste` × 1
- `sustainability` × 1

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
