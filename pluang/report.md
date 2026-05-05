# Word Count Report: https://www.pluang.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 38,979
- **env_word_count:** 22
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `id` → [https://pluang.com/](https://pluang.com/)
- `en` → [https://pluang.com/en](https://pluang.com/en)

## Sources cited (pages crawled)

1. [https://pluang.com/](https://pluang.com/) — `id`, 1,080 tokens, 1 env hits — keywords: `emiten`×1
2. [https://pluang.com/reports/impact-report](https://pluang.com/reports/impact-report) — `id`, 1,240 tokens, 2 env hits — keywords: `emiten`×1, `sustainable`×1
3. [https://pluang.com/explore/crypto/futures](https://pluang.com/explore/crypto/futures) — `id`, 648 tokens, 1 env hits — keywords: `emiten`×1
4. [https://pluang.com/tnc/bsc-terms](https://pluang.com/tnc/bsc-terms) — `id`, 11,335 tokens, 2 env hits — keywords: `emiten`×2
5. [https://pluang.com/fitur/pluang-web-trading](https://pluang.com/fitur/pluang-web-trading) — `id`, 947 tokens, 1 env hits — keywords: `emiten`×1
6. [https://pluang.com/akademi/berita-analisis](https://pluang.com/akademi/berita-analisis) — `id`, 1,108 tokens, 2 env hits — keywords: `emiten`×2
7. [https://pluang.com/tnc/crypto-currency-trading-rules](https://pluang.com/tnc/crypto-currency-trading-rules) — `id`, 9,946 tokens, 2 env hits — keywords: `emiten`×2
8. [https://pluang.com/biaya?feesTab=Gold](https://pluang.com/biaya?feesTab=Gold) — `id`, 599 tokens, 1 env hits — keywords: `emiten`×1
9. [https://pluang.com/produk/options-trading?utm_source=PluangWebBanner&utm_medium=OptionsTrading&utm_campaign=Direct+Traffic](https://pluang.com/produk/options-trading?utm_source=PluangWebBanner&utm_medium=OptionsTrading&utm_campaign=Direct+Traffic) — `id`, 1,357 tokens, 1 env hits — keywords: `emiten`×1
10. [https://pluang.com/explore/search?query=E](https://pluang.com/explore/search?query=E) — `mixed`, 1,177 tokens, 1 env hits — keywords: `emiten`×1
11. [https://pluang.com/akademi/kamus](https://pluang.com/akademi/kamus) — `id`, 634 tokens, 2 env hits — keywords: `emiten`×2
12. [https://pluang.com/explore/search?query=P](https://pluang.com/explore/search?query=P) — `en`, 1,704 tokens, 2 env hits — keywords: `emiten`×1, `solar`×1
13. [https://pluang.com/hubungi-pluang](https://pluang.com/hubungi-pluang) — `id`, 337 tokens, 1 env hits — keywords: `emiten`×1
14. [https://pluang.com/tnc/mutualfund-terms](https://pluang.com/tnc/mutualfund-terms) — `id`, 6,125 tokens, 2 env hits — keywords: `emiten`×2
15. [https://pluang.com/fitur/24-hour-market](https://pluang.com/fitur/24-hour-market) — `id`, 742 tokens, 1 env hits — keywords: `emiten`×1

## Env-word breakdown (matched, in original language)

- `emiten` × 20
- `sustainable` × 1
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
