# Word Count Report: https://www.flow-cares.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,075
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://flow-cares.ai/](https://flow-cares.ai/)

## Sources cited (pages crawled)

1. [https://flow-cares.ai/](https://flow-cares.ai/) — `id`, 840 tokens, 0 env hits
2. [https://flow-cares.ai/all-you-need-to-know-about-personal-loans](https://flow-cares.ai/all-you-need-to-know-about-personal-loans) — `en`, 723 tokens, 0 env hits
3. [https://flow-cares.ai/2020-is-about-to-end-have-you-had-a-financial-evaluation](https://flow-cares.ai/2020-is-about-to-end-have-you-had-a-financial-evaluation) — `en`, 881 tokens, 0 env hits
4. [https://flow-cares.ai/our-company/our-mission](https://flow-cares.ai/our-company/our-mission) — `mixed`, 149 tokens, 0 env hits
5. [https://flow-cares.ai/panduan/this-is-the-importance-of-talking-about-finances-with-couples](https://flow-cares.ai/panduan/this-is-the-importance-of-talking-about-finances-with-couples) — `id`, 141 tokens, 0 env hits
6. [https://flow-cares.ai/panduan/2020-is-about-to-end-have-you-had-a-financial-evaluation](https://flow-cares.ai/panduan/2020-is-about-to-end-have-you-had-a-financial-evaluation) — `id`, 126 tokens, 0 env hits
7. [https://flow-cares.ai/artikel](https://flow-cares.ai/artikel) — `id`, 320 tokens, 0 env hits
8. [https://flow-cares.ai/panduan](https://flow-cares.ai/panduan) — `id`, 151 tokens, 0 env hits
9. [https://flow-cares.ai/know-your-credit-personal-loans-credit-cards-and-bnpl](https://flow-cares.ai/know-your-credit-personal-loans-credit-cards-and-bnpl) — `en`, 820 tokens, 0 env hits
10. [https://flow-cares.ai/kontak](https://flow-cares.ai/kontak) — `id`, 118 tokens, 0 env hits
11. [https://flow-cares.ai/kebijakan-pribadi/informasi-hukum](https://flow-cares.ai/kebijakan-pribadi/informasi-hukum) — `id`, 126 tokens, 0 env hits
12. [https://flow-cares.ai/perusahaan-kami](https://flow-cares.ai/perusahaan-kami) — `id`, 346 tokens, 0 env hits
13. [https://flow-cares.ai/cabinet/id/auth/checkdb](https://flow-cares.ai/cabinet/id/auth/checkdb) — `en`, 2 tokens, 0 env hits
14. [https://flow-cares.ai/kebijakan-pribadi](https://flow-cares.ai/kebijakan-pribadi) — `id`, 1,205 tokens, 0 env hits
15. [https://flow-cares.ai/panduan/pay-later-or-pain-later](https://flow-cares.ai/panduan/pay-later-or-pain-later) — `id`, 127 tokens, 0 env hits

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
