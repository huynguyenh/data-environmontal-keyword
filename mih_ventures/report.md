# Word Count Report: https://www.mih.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,425
- **env_word_count:** 8
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://mih.vc/](https://mih.vc/)

## Sources cited (pages crawled)

1. [https://mih.vc/](https://mih.vc/) — `en`, 107 tokens, 0 env hits
2. [https://mih.vc/portfolio](https://mih.vc/portfolio) — `en`, 35 tokens, 0 env hits
3. [https://mih.vc/ethereum-2-0](https://mih.vc/ethereum-2-0) — `en`, 1,901 tokens, 2 env hits — keywords: `eco-friendly`×1, `energy-efficient`×1
4. [https://mih.vc/work-with-us](https://mih.vc/work-with-us) — `en`, 16 tokens, 0 env hits
5. [https://mih.vc/marlin-protocol](https://mih.vc/marlin-protocol) — `en`, 1,995 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://mih.vc/frontier-wallet](https://mih.vc/frontier-wallet) — `en`, 1,119 tokens, 0 env hits
7. [https://mih.vc/hypernet](https://mih.vc/hypernet) — `en`, 1,252 tokens, 5 env hits — keywords: `wasted`×2, `wasting`×1, `energy`×1, `environment`×1
8. [https://mih.vc/category/market-research](https://mih.vc/category/market-research) — `?`, 0 tokens, 0 env hits
9. [https://mih.vc/category/blog](https://mih.vc/category/blog) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `wasted` × 2
- `eco-friendly` × 1
- `energy-efficient` × 1
- `sustainability` × 1
- `wasting` × 1
- `energy` × 1
- `environment` × 1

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
