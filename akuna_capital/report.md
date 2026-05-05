# Word Count Report: https://akunacapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,757
- **env_word_count:** 7
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://akunacapital.com/](https://akunacapital.com/)

## Sources cited (pages crawled)

1. [https://akunacapital.com/](https://akunacapital.com/) — `en`, 171 tokens, 0 env hits
2. [https://akunacapital.com/what-we-do/quant](https://akunacapital.com/what-we-do/quant) — `en`, 182 tokens, 1 env hits — keywords: `environment`×1
3. [https://akunacapital.com/what-we-do/trading](https://akunacapital.com/what-we-do/trading) — `en`, 226 tokens, 0 env hits
4. [https://akunacapital.com/what-we-do](https://akunacapital.com/what-we-do) — `en`, 233 tokens, 1 env hits — keywords: `environment`×1
5. [https://akunacapital.com/what-we-do/technology](https://akunacapital.com/what-we-do/technology) — `en`, 158 tokens, 1 env hits — keywords: `environment`×1
6. [https://akunacapital.com/what-we-do/operations](https://akunacapital.com/what-we-do/operations) — `en`, 109 tokens, 1 env hits — keywords: `environment`×1
7. [https://akunacapital.com/who-we-are](https://akunacapital.com/who-we-are) — `en`, 369 tokens, 1 env hits — keywords: `water`×1
8. [https://akunacapital.com/work-with-us/experienced](https://akunacapital.com/work-with-us/experienced) — `en`, 108 tokens, 0 env hits
9. [https://akunacapital.com/work-with-us/early-careers](https://akunacapital.com/work-with-us/early-careers) — `en`, 116 tokens, 0 env hits
10. [https://akunacapital.com/options-market-making](https://akunacapital.com/options-market-making) — `en`, 73 tokens, 0 env hits
11. [https://akunacapital.com/work-with-us/internships](https://akunacapital.com/work-with-us/internships) — `en`, 215 tokens, 0 env hits
12. [https://akunacapital.com/work-with-us](https://akunacapital.com/work-with-us) — `en`, 144 tokens, 0 env hits
13. [https://akunacapital.com/work-with-us/life-at-akuna](https://akunacapital.com/work-with-us/life-at-akuna) — `en`, 546 tokens, 2 env hits — keywords: `environment`×1, `recharge`×1
14. [https://akunacapital.com/work-with-us/options-101](https://akunacapital.com/work-with-us/options-101) — `en`, 107 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `water` × 1
- `recharge` × 1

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
