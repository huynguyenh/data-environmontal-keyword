# Word Count Report: https://www.crusade-partners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,712
- **env_word_count:** 7
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://crusade-partners.com/](https://crusade-partners.com/)

## Sources cited (pages crawled)

1. [https://crusade-partners.com/](https://crusade-partners.com/) — `en`, 342 tokens, 0 env hits
2. [https://crusade-partners.com/about-us](https://crusade-partners.com/about-us) — `en`, 183 tokens, 0 env hits
3. [https://crusade-partners.com/pomelo](https://crusade-partners.com/pomelo) — `en`, 183 tokens, 0 env hits
4. [https://crusade-partners.com/stofee](https://crusade-partners.com/stofee) — `en`, 113 tokens, 0 env hits
5. [https://crusade-partners.com/easygop](https://crusade-partners.com/easygop) — `en`, 179 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://crusade-partners.com/clearbot](https://crusade-partners.com/clearbot) — `en`, 179 tokens, 2 env hits — keywords: `sustainability`×1, `water`×1
7. [https://crusade-partners.com/news](https://crusade-partners.com/news) — `en`, 213 tokens, 1 env hits — keywords: `waterways`×1
8. [https://crusade-partners.com/brick](https://crusade-partners.com/brick) — `en`, 113 tokens, 0 env hits
9. [https://crusade-partners.com/mystifly](https://crusade-partners.com/mystifly) — `en`, 136 tokens, 1 env hits — keywords: `air`×1
10. [https://crusade-partners.com/istoreisend](https://crusade-partners.com/istoreisend) — `en`, 188 tokens, 0 env hits
11. [https://crusade-partners.com/grouu](https://crusade-partners.com/grouu) — `en`, 154 tokens, 2 env hits — keywords: `natural`×2
12. [https://crusade-partners.com/hd](https://crusade-partners.com/hd) — `en`, 164 tokens, 0 env hits
13. [https://crusade-partners.com/gushcloud](https://crusade-partners.com/gushcloud) — `en`, 143 tokens, 0 env hits
14. [https://crusade-partners.com/bongo](https://crusade-partners.com/bongo) — `en`, 266 tokens, 0 env hits
15. [https://crusade-partners.com/turnkey-lender](https://crusade-partners.com/turnkey-lender) — `en`, 156 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 2
- `sustainable` × 1
- `sustainability` × 1
- `water` × 1
- `waterways` × 1
- `air` × 1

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
