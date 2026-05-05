# Word Count Report: https://www.newtownpartners.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,921
- **env_word_count:** 14
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://newtownpartners.com/](https://newtownpartners.com/)

## Sources cited (pages crawled)

1. [https://newtownpartners.com/](https://newtownpartners.com/) — `en`, 586 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://newtownpartners.com/about/company-profile](https://newtownpartners.com/about/company-profile) — `en`, 495 tokens, 0 env hits
3. [https://newtownpartners.com/newtown-mezzanine-impact-fund](https://newtownpartners.com/newtown-mezzanine-impact-fund) — `?`, 0 tokens, 0 env hits
4. [https://newtownpartners.com/about/news](https://newtownpartners.com/about/news) — `en`, 2,013 tokens, 5 env hits — keywords: `solar`×3, `energy`×2
5. [https://newtownpartners.com/about/portfolio-of-companies](https://newtownpartners.com/about/portfolio-of-companies) — `en`, 608 tokens, 1 env hits — keywords: `air`×1
6. [https://newtownpartners.com/newtown-impact-credit-fund](https://newtownpartners.com/newtown-impact-credit-fund) — `en`, 300 tokens, 1 env hits — keywords: `preservation`×1
7. [https://newtownpartners.com/about](https://newtownpartners.com/about) — `en`, 241 tokens, 0 env hits
8. [https://newtownpartners.com/about/exits](https://newtownpartners.com/about/exits) — `en`, 206 tokens, 0 env hits
9. [https://newtownpartners.com/about/partner-profiles](https://newtownpartners.com/about/partner-profiles) — `en`, 771 tokens, 0 env hits
10. [https://newtownpartners.com/about/director-profiles](https://newtownpartners.com/about/director-profiles) — `?`, 0 tokens, 0 env hits
11. [https://newtownpartners.com/insights](https://newtownpartners.com/insights) — `en`, 1,315 tokens, 1 env hits — keywords: `natural`×1
12. [https://newtownpartners.com/why-we-back-business-models](https://newtownpartners.com/why-we-back-business-models) — `en`, 575 tokens, 2 env hits — keywords: `energy`×2
13. [https://newtownpartners.com/why-newtown-partners-is-betting-on-credit](https://newtownpartners.com/why-newtown-partners-is-betting-on-credit) — `en`, 1,189 tokens, 3 env hits — keywords: `waters`×1, `erodes`×1, `preserves`×1
14. [https://newtownpartners.com/entrepreneurs/dragons-den](https://newtownpartners.com/entrepreneurs/dragons-den) — `en`, 157 tokens, 0 env hits
15. [https://newtownpartners.com/entrepreneurs/pitch](https://newtownpartners.com/entrepreneurs/pitch) — `en`, 465 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `solar` × 3
- `sustainable` × 1
- `air` × 1
- `preservation` × 1
- `natural` × 1
- `waters` × 1
- `erodes` × 1
- `preserves` × 1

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
