# Word Count Report: https://mg-capital.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 614
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `ja` → [https://mg-capital.jp/](https://mg-capital.jp/)

## Sources cited (pages crawled)

1. [https://mg-capital.jp/](https://mg-capital.jp/) — `ja`, 35 tokens, 0 env hits
2. [https://mg-capital.jp/real-estate](https://mg-capital.jp/real-estate) — `ja`, 44 tokens, 0 env hits
3. [https://mg-capital.jp/news](https://mg-capital.jp/news) — `ja`, 46 tokens, 0 env hits
4. [https://mg-capital.jp/outline](https://mg-capital.jp/outline) — `ja`, 81 tokens, 0 env hits
5. [https://mg-capital.jp/investment](https://mg-capital.jp/investment) — `ja`, 18 tokens, 0 env hits
6. [https://mg-capital.jp/business](https://mg-capital.jp/business) — `ja`, 33 tokens, 0 env hits
7. [https://mg-capital.jp/sitemap.html](https://mg-capital.jp/sitemap.html) — `en`, 156 tokens, 0 env hits
8. [https://mg-capital.jp/business/business_category/%e4%b8%8d%e5%8b%95%e7%94%a3%e8%b3%83%e8%b2%b8%e4%ba%8b%e6%a5%ad](https://mg-capital.jp/business/business_category/%e4%b8%8d%e5%8b%95%e7%94%a3%e8%b3%83%e8%b2%b8%e4%ba%8b%e6%a5%ad) — `ja`, 29 tokens, 0 env hits
9. [https://mg-capital.jp/business/business_category/%e5%8f%8e%e7%9b%8a%e4%b8%8d%e5%8b%95%e7%94%a3%e4%ba%8b%e6%a5%ad](https://mg-capital.jp/business/business_category/%e5%8f%8e%e7%9b%8a%e4%b8%8d%e5%8b%95%e7%94%a3%e4%ba%8b%e6%a5%ad) — `ja`, 33 tokens, 0 env hits
10. [https://mg-capital.jp/real-estate-rental](https://mg-capital.jp/real-estate-rental) — `ja`, 20 tokens, 0 env hits
11. [https://mg-capital.jp/business/430](https://mg-capital.jp/business/430) — `ja`, 26 tokens, 0 env hits
12. [https://mg-capital.jp/business/417](https://mg-capital.jp/business/417) — `ja`, 24 tokens, 0 env hits
13. [https://mg-capital.jp/business/418](https://mg-capital.jp/business/418) — `ja`, 21 tokens, 0 env hits
14. [https://mg-capital.jp/business/480](https://mg-capital.jp/business/480) — `ja`, 23 tokens, 0 env hits
15. [https://mg-capital.jp/business/67](https://mg-capital.jp/business/67) — `ja`, 25 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
