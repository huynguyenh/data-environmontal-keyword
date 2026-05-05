# Word Count Report: https://www.leland.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,778
- **env_word_count:** 8
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://leland.ventures/](https://leland.ventures/)

## Sources cited (pages crawled)

1. [https://leland.ventures/](https://leland.ventures/) — `en`, 3,106 tokens, 0 env hits
2. [https://leland.ventures/portfolio](https://leland.ventures/portfolio) — `ca`, 402 tokens, 0 env hits
3. [https://leland.ventures/blog](https://leland.ventures/blog) — `en`, 448 tokens, 0 env hits
4. [https://leland.ventures/blog/artificial-intelligence](https://leland.ventures/blog/artificial-intelligence) — `en`, 831 tokens, 2 env hits — keywords: `eroding`×1, `watermarking`×1
5. [https://leland.ventures/blog/perp-trading](https://leland.ventures/blog/perp-trading) — `en`, 799 tokens, 5 env hits — keywords: `sustainable`×2, `toxic`×2, `recycling`×1
6. [https://leland.ventures/portfolio/zkpass](https://leland.ventures/portfolio/zkpass) — `ca`, 751 tokens, 0 env hits
7. [https://leland.ventures/portfolio/cetusprotocol](https://leland.ventures/portfolio/cetusprotocol) — `ca`, 552 tokens, 0 env hits
8. [https://leland.ventures/portfolio/myxfinance](https://leland.ventures/portfolio/myxfinance) — `ca`, 516 tokens, 0 env hits
9. [https://leland.ventures/blog/finance-at-the-frontier](https://leland.ventures/blog/finance-at-the-frontier) — `en`, 828 tokens, 1 env hits — keywords: `environments`×1
10. [https://leland.ventures/portfolio/holoworld](https://leland.ventures/portfolio/holoworld) — `ca`, 411 tokens, 0 env hits
11. [https://leland.ventures/portfolio/goat-network](https://leland.ventures/portfolio/goat-network) — `ca`, 524 tokens, 0 env hits
12. [https://leland.ventures/portfolio/dappos](https://leland.ventures/portfolio/dappos) — `ca`, 470 tokens, 0 env hits
13. [https://leland.ventures/portfolio/balance](https://leland.ventures/portfolio/balance) — `ca`, 1,120 tokens, 0 env hits
14. [https://leland.ventures/portfolio/moonbox](https://leland.ventures/portfolio/moonbox) — `ca`, 348 tokens, 0 env hits
15. [https://leland.ventures/portfolio/de-fi](https://leland.ventures/portfolio/de-fi) — `ca`, 672 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `toxic` × 2
- `eroding` × 1
- `watermarking` × 1
- `recycling` × 1
- `environments` × 1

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
