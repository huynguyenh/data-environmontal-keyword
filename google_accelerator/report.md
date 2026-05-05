# Word Count Report: https://startup.google.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,932
- **env_word_count:** 32
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://startup.google.com/](https://startup.google.com/)

## Sources cited (pages crawled)

1. [https://startup.google.com/](https://startup.google.com/) — `en`, 487 tokens, 0 env hits
2. [https://startup.google.com/about-us](https://startup.google.com/about-us) — `en`, 412 tokens, 3 env hits — keywords: `waste`×2, `water`×1
3. [https://startup.google.com/products](https://startup.google.com/products) — `en`, 2,863 tokens, 1 env hits — keywords: `natural`×1
4. [https://startup.google.com/community](https://startup.google.com/community) — `en`, 332 tokens, 0 env hits
5. [https://startup.google.com/alumni/directory](https://startup.google.com/alumni/directory) — `en`, 474 tokens, 8 env hits — keywords: `energy`×4, `environment`×2, `sustainability`×2
6. [https://startup.google.com/gemini](https://startup.google.com/gemini) — `en`, 1,517 tokens, 4 env hits — keywords: `environment`×3, `natural`×1
7. [https://startup.google.com/alumni/stories/botco-ai](https://startup.google.com/alumni/stories/botco-ai) — `en`, 1,326 tokens, 0 env hits
8. [https://startup.google.com/alumni/stories/moody-month](https://startup.google.com/alumni/stories/moody-month) — `en`, 1,080 tokens, 0 env hits
9. [https://startup.google.com/programs](https://startup.google.com/programs) — `en`, 375 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://startup.google.com/alumni/stories/callyope](https://startup.google.com/alumni/stories/callyope) — `en`, 677 tokens, 0 env hits
11. [https://startup.google.com/cloud](https://startup.google.com/cloud) — `en`, 706 tokens, 0 env hits
12. [https://startup.google.com/gemini/multimedia-library](https://startup.google.com/gemini/multimedia-library) — `en`, 7,391 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
13. [https://startup.google.com/alumni](https://startup.google.com/alumni) — `en`, 1,331 tokens, 3 env hits — keywords: `water`×2, `sustainability`×1
14. [https://startup.google.com/directory?industry=sustainability-cleantech](https://startup.google.com/directory?industry=sustainability-cleantech) — `?`, 0 tokens, 0 env hits
15. [https://startup.google.com/alumni/stories](https://startup.google.com/alumni/stories) — `en`, 1,961 tokens, 10 env hits — keywords: `sustainability`×4, `climate`×1, `sustainable`×1, `solar`×1, `energy`×1, `waste`×1, `water`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 7
- `environment` × 6
- `energy` × 5
- `water` × 4
- `waste` × 3
- `natural` × 3
- `sustainable` × 2
- `climate` × 1
- `solar` × 1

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
