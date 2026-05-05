# Word Count Report: https://www.angoventures.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id, ja (primary: `id`)
- **translated:** 0
- **total_word_count:** 8,518
- **env_word_count:** 29
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `id` → [https://angoventures.id/](https://angoventures.id/)
- `ja` → [https://angoventures.id/ja/%e6%97%a5%e6%9c%ac%e8%aa%9e/](https://angoventures.id/ja/%e6%97%a5%e6%9c%ac%e8%aa%9e/)

## Sources cited (pages crawled)

1. [https://angoventures.id/](https://angoventures.id/) — `id`, 516 tokens, 0 env hits
2. [https://angoventures.id/media-2](https://angoventures.id/media-2) — `id`, 511 tokens, 0 env hits
3. [https://angoventures.id/portfolio](https://angoventures.id/portfolio) — `id`, 870 tokens, 5 env hits — keywords: `sustainable`×2, `sustainability`×2, `natural`×1
4. [https://angoventures.id/management-team](https://angoventures.id/management-team) — `id`, 787 tokens, 0 env hits
5. [https://angoventures.id/our-team](https://angoventures.id/our-team) — `en`, 2,993 tokens, 18 env hits — keywords: `waste`×4, `sustainable`×4, `energy`×2, `environment`×2, `natural`×2, `sustainability`×2, `emissions`×1, `climate`×1
6. [https://angoventures.id/sme-financing](https://angoventures.id/sme-financing) — `id`, 172 tokens, 0 env hits
7. [https://angoventures.id/social-business](https://angoventures.id/social-business) — `id`, 384 tokens, 3 env hits — keywords: `sustainability`×1, `sustainable`×1, `natural`×1
8. [https://angoventures.id/volunteer](https://angoventures.id/volunteer) — `id`, 123 tokens, 0 env hits
9. [https://angoventures.id/japanese-investors](https://angoventures.id/japanese-investors) — `en`, 246 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://angoventures.id/commercial-business](https://angoventures.id/commercial-business) — `id`, 563 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
11. [https://angoventures.id/indonesian-investors](https://angoventures.id/indonesian-investors) — `id`, 304 tokens, 0 env hits
12. [https://angoventures.id/our-story](https://angoventures.id/our-story) — `en`, 639 tokens, 0 env hits
13. [https://angoventures.id/non-monetary](https://angoventures.id/non-monetary) — `id`, 224 tokens, 0 env hits
14. [https://angoventures.id/get-funding](https://angoventures.id/get-funding) — `id`, 76 tokens, 0 env hits
15. [https://angoventures.id/mentor](https://angoventures.id/mentor) — `id`, 110 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `sustainability` × 6
- `natural` × 4
- `waste` × 4
- `energy` × 2
- `environment` × 2
- `emissions` × 1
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
