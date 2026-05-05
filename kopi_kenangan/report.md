# Word Count Report: https://www.kopikenangan.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,483
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://kopikenangan.com/](https://kopikenangan.com/)

## Sources cited (pages crawled)

1. [https://kopikenangan.com/](https://kopikenangan.com/) — `en`, 246 tokens, 0 env hits
2. [https://kopikenangan.com/about](https://kopikenangan.com/about) — `en`, 231 tokens, 0 env hits
3. [https://kopikenangan.com/about-folder](https://kopikenangan.com/about-folder) — `?`, 0 tokens, 0 env hits
4. [https://kopikenangan.com/petualangan-rasa-onepiece-tahilalats](https://kopikenangan.com/petualangan-rasa-onepiece-tahilalats) — `id`, 295 tokens, 0 env hits
5. [https://kopikenangan.com/kopi-kenangan-botol](https://kopikenangan.com/kopi-kenangan-botol) — `id`, 466 tokens, 0 env hits
6. [https://kopikenangan.com/gebyar-kenangan-november](https://kopikenangan.com/gebyar-kenangan-november) — `?`, 0 tokens, 0 env hits
7. [https://kopikenangan.com/outlets](https://kopikenangan.com/outlets) — `id`, 1,511 tokens, 1 env hits — keywords: `waterpark`×1
8. [https://kopikenangan.com/kiss-food-selection](https://kopikenangan.com/kiss-food-selection) — `id`, 1,971 tokens, 0 env hits
9. [https://kopikenangan.com/dreamy-choco-series](https://kopikenangan.com/dreamy-choco-series) — `id`, 254 tokens, 0 env hits
10. [https://kopikenangan.com/pesta-cashback](https://kopikenangan.com/pesta-cashback) — `id`, 245 tokens, 0 env hits
11. [https://kopikenangan.com/news](https://kopikenangan.com/news) — `id`, 508 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://kopikenangan.com/pasal-pasanganideal](https://kopikenangan.com/pasal-pasanganideal) — `id`, 39 tokens, 0 env hits
13. [https://kopikenangan.com/kenangan-academy](https://kopikenangan.com/kenangan-academy) — `id`, 213 tokens, 0 env hits
14. [https://kopikenangan.com/kenangan-beans](https://kopikenangan.com/kenangan-beans) — `id`, 919 tokens, 1 env hits — keywords: `waterpark`×1
15. [https://kopikenangan.com/vip](https://kopikenangan.com/vip) — `id`, 585 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterpark` × 2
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
