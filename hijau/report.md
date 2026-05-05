# Word Count Report: https://www.hijau.co.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,196
- **env_word_count:** 41
- **env_orientation_raw:** 3.43%

## Multi-language alternates declared by site

- `en` → [https://hijau.co.id/en](https://hijau.co.id/en)

## Sources cited (pages crawled)

1. [https://hijau.co.id/en](https://hijau.co.id/en) — `en`, 36 tokens, 1 env hits — keywords: `energy`×1
2. [https://hijau.co.id/en/about-us](https://hijau.co.id/en/about-us) — `id`, 118 tokens, 4 env hits — keywords: `energy`×2, `sustainable`×2
3. [https://hijau.co.id/en/esg](https://hijau.co.id/en/esg) — `id`, 58 tokens, 0 env hits
4. [https://hijau.co.id/about-us](https://hijau.co.id/about-us) — `id`, 118 tokens, 4 env hits — keywords: `energy`×2, `sustainable`×2
5. [https://hijau.co.id/esg](https://hijau.co.id/esg) — `id`, 58 tokens, 0 env hits
6. [https://hijau.co.id/zh_CN/about-us](https://hijau.co.id/zh_CN/about-us) — `id`, 66 tokens, 0 env hits
7. [https://hijau.co.id/ko_KR/about-us](https://hijau.co.id/ko_KR/about-us) — `id`, 66 tokens, 0 env hits
8. [https://hijau.co.id/zh_CN/esg](https://hijau.co.id/zh_CN/esg) — `id`, 51 tokens, 0 env hits
9. [https://hijau.co.id/ko_KR/esg](https://hijau.co.id/ko_KR/esg) — `id`, 51 tokens, 0 env hits
10. [https://hijau.co.id/en/solar-as-a-service](https://hijau.co.id/en/solar-as-a-service) — `en`, 79 tokens, 7 env hits — keywords: `sustainable`×4, `energy`×2, `solar`×1
11. [https://hijau.co.id/en/cooling-as-a-service](https://hijau.co.id/en/cooling-as-a-service) — `en`, 69 tokens, 4 env hits — keywords: `sustainable`×2, `energy`×2
12. [https://hijau.co.id/en/whistleblowing](https://hijau.co.id/en/whistleblowing) — `en`, 102 tokens, 1 env hits — keywords: `environment`×1
13. [https://hijau.co.id/en/my/home](https://hijau.co.id/en/my/home) — `mixed`, 2 tokens, 0 env hits
14. [https://hijau.co.id/en/portfolio](https://hijau.co.id/en/portfolio) — `en`, 223 tokens, 15 env hits — keywords: `solar`×5, `carbon`×4, `energy`×3, `sustainable`×1, `emissions`×1, `energy-efficient`×1
15. [https://hijau.co.id/en/blog](https://hijau.co.id/en/blog) — `en`, 99 tokens, 5 env hits — keywords: `solar`×3, `energy`×2

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `sustainable` × 11
- `solar` × 9
- `carbon` × 4
- `environment` × 1
- `emissions` × 1
- `energy-efficient` × 1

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
