# Word Count Report: https://www.strideventures.global

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,563
- **env_word_count:** 35
- **env_orientation_raw:** 0.33%

## Multi-language alternates declared by site

- `en` → [https://strideventures.global/](https://strideventures.global/)

## Sources cited (pages crawled)

1. [https://strideventures.global/](https://strideventures.global/) — `en`, 708 tokens, 6 env hits — keywords: `sustainable`×2, `recycling`×1, `recycles`×1, `energy`×1, `preserving`×1
2. [https://strideventures.global/about-us](https://strideventures.global/about-us) — `en`, 730 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://strideventures.global/about-us?bcc1a259_page=2](https://strideventures.global/about-us?bcc1a259_page=2) — `en`, 735 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://strideventures.global/about-us?bcc1a259_page=1](https://strideventures.global/about-us?bcc1a259_page=1) — `en`, 730 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://strideventures.global/about-us?bcc1a259_page=3](https://strideventures.global/about-us?bcc1a259_page=3) — `en`, 721 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://strideventures.global/about-us?bcc1a259_page=4](https://strideventures.global/about-us?bcc1a259_page=4) — `en`, 717 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://strideventures.global/about-us?bcc1a259_page=5](https://strideventures.global/about-us?bcc1a259_page=5) — `en`, 713 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://strideventures.global/about-us?bcc1a259_page=6](https://strideventures.global/about-us?bcc1a259_page=6) — `en`, 719 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://strideventures.global/about-us?bcc1a259_page=7](https://strideventures.global/about-us?bcc1a259_page=7) — `en`, 718 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://strideventures.global/regulatory-disclosures](https://strideventures.global/regulatory-disclosures) — `en`, 506 tokens, 0 env hits
11. [https://strideventures.global/offerings/venture-debt](https://strideventures.global/offerings/venture-debt) — `en`, 711 tokens, 3 env hits — keywords: `preserve`×2, `sustainable`×1
12. [https://strideventures.global/news](https://strideventures.global/news) — `en`, 306 tokens, 0 env hits
13. [https://strideventures.global/portfolio](https://strideventures.global/portfolio) — `en`, 703 tokens, 4 env hits — keywords: `water`×2, `sustainability`×1, `purification`×1
14. [https://strideventures.global/resources](https://strideventures.global/resources) — `en`, 884 tokens, 7 env hits — keywords: `energy`×2, `carbon`×2, `preserving`×1, `sustainable`×1, `sustainability`×1
15. [https://strideventures.global/blog](https://strideventures.global/blog) — `en`, 962 tokens, 7 env hits — keywords: `energy`×2, `sustainable`×2, `sustainability`×2, `climate`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 14
- `energy` × 5
- `sustainability` × 4
- `preserving` × 2
- `preserve` × 2
- `water` × 2
- `carbon` × 2
- `recycling` × 1
- `recycles` × 1
- `purification` × 1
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
