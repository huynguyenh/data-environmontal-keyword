# Word Count Report: https://www.tcconsulting.co.jp/tkcv

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** jp (primary: `jp`)
- **translated:** 0
- **total_word_count:** 5,049
- **env_word_count:** 8
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `jp` → [https://tcconsulting.co.jp/tkcv](https://tcconsulting.co.jp/tkcv)

## Sources cited (pages crawled)

1. [https://tcconsulting.co.jp/tkcv](https://tcconsulting.co.jp/tkcv) — `en`, 2,339 tokens, 8 env hits — keywords: `environmental`×3, `energy`×2, `sustainable`×1, `environment`×1, `natural`×1
2. [https://tcconsulting.co.jp/about](https://tcconsulting.co.jp/about) — `?`, 0 tokens, 0 env hits
3. [https://tcconsulting.co.jp/english/fund02](https://tcconsulting.co.jp/english/fund02) — `en`, 535 tokens, 0 env hits
4. [https://tcconsulting.co.jp/english/profile](https://tcconsulting.co.jp/english/profile) — `en`, 378 tokens, 0 env hits
5. [https://tcconsulting.co.jp/fund/about](https://tcconsulting.co.jp/fund/about) — `ja`, 69 tokens, 0 env hits
6. [https://tcconsulting.co.jp/english/fund01](https://tcconsulting.co.jp/english/fund01) — `en`, 408 tokens, 0 env hits
7. [https://tcconsulting.co.jp/english](https://tcconsulting.co.jp/english) — `en`, 372 tokens, 0 env hits
8. [https://tcconsulting.co.jp/tkcv/jp](https://tcconsulting.co.jp/tkcv/jp) — `ja`, 237 tokens, 0 env hits
9. [https://tcconsulting.co.jp/en](https://tcconsulting.co.jp/en) — `?`, 0 tokens, 0 env hits
10. [https://tcconsulting.co.jp/company](https://tcconsulting.co.jp/company) — `ja`, 90 tokens, 0 env hits
11. [https://tcconsulting.co.jp/english/company](https://tcconsulting.co.jp/english/company) — `en`, 183 tokens, 0 env hits
12. [https://tcconsulting.co.jp/consulting/service/service01](https://tcconsulting.co.jp/consulting/service/service01) — `ja`, 106 tokens, 0 env hits
13. [https://tcconsulting.co.jp/consulting/service/service02](https://tcconsulting.co.jp/consulting/service/service02) — `ja`, 87 tokens, 0 env hits
14. [https://tcconsulting.co.jp/consulting/service/service03](https://tcconsulting.co.jp/consulting/service/service03) — `ja`, 166 tokens, 0 env hits
15. [https://tcconsulting.co.jp/consulting/service/service04](https://tcconsulting.co.jp/consulting/service/service04) — `ja`, 79 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 3
- `energy` × 2
- `sustainable` × 1
- `environment` × 1
- `natural` × 1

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
