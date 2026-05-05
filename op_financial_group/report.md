# Word Count Report: https://www.op.fi

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** fi, sv, en (primary: `fi`)
- **translated:** 0
- **total_word_count:** 1,451
- **env_word_count:** 19
- **env_orientation_raw:** 1.31%

## Multi-language alternates declared by site

- `fi` → [https://www.op.fi/etusivu](https://www.op.fi/etusivu)
- `sv` → [https://www.op.fi/sv/ingangssidan](https://www.op.fi/sv/ingangssidan)
- `en` → [https://www.op.fi/en/home-page](https://www.op.fi/en/home-page)

## Sources cited (pages crawled)

1. [https://op.fi/](https://op.fi/) — `fi`, 38 tokens, 0 env hits
2. [https://op.fi/sv/privatkunder/sparande-och-placering/aktieplaceringar/foretradesemission-tamturbo-abp-25.11.-12.12.2024](https://op.fi/sv/privatkunder/sparande-och-placering/aktieplaceringar/foretradesemission-tamturbo-abp-25.11.-12.12.2024) — `sv`, 47 tokens, 0 env hits
3. [https://op.fi/en/op-financial-group/about-us](https://op.fi/en/op-financial-group/about-us) — `en`, 35 tokens, 0 env hits
4. [https://op.fi/en/op-financial-group/corporate-social-responsibility](https://op.fi/en/op-financial-group/corporate-social-responsibility) — `en`, 37 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://op.fi/en/corporate-customers/financing/sustainable-finance-solutions](https://op.fi/en/corporate-customers/financing/sustainable-finance-solutions) — `en`, 324 tokens, 16 env hits — keywords: `sustainable`×5, `energy`×3, `sustainability`×2, `emissions`×2, `energy-efficient`×1, `waste`×1, `air`×1, `environmental`×1
6. [https://op.fi/en/op-financial-group/about-us/op-in-brief](https://op.fi/en/op-financial-group/about-us/op-in-brief) — `en`, 40 tokens, 0 env hits
7. [https://op.fi/en/op-financial-group/about-us/corporate-governance](https://op.fi/en/op-financial-group/about-us/corporate-governance) — `en`, 40 tokens, 0 env hits
8. [https://op.fi/en/op-financial-group/about-us/cooperative-bank-federations](https://op.fi/en/op-financial-group/about-us/cooperative-bank-federations) — `en`, 39 tokens, 0 env hits
9. [https://op.fi/en/op-financial-group/about-us/cooperative-basis](https://op.fi/en/op-financial-group/about-us/cooperative-basis) — `en`, 38 tokens, 0 env hits
10. [https://op.fi/en/op-financial-group/about-us/procurement](https://op.fi/en/op-financial-group/about-us/procurement) — `en`, 38 tokens, 0 env hits
11. [https://op.fi/en/op-financial-group/about-us/content](https://op.fi/en/op-financial-group/about-us/content) — `en`, 625 tokens, 2 env hits — keywords: `sustainable`×2
12. [https://op.fi/en/op-financial-group/about-us/op-financial-group-contact-information](https://op.fi/en/op-financial-group/about-us/op-financial-group-contact-information) — `en`, 40 tokens, 0 env hits
13. [https://op.fi/en/op-financial-group/about-us/financial-institutions](https://op.fi/en/op-financial-group/about-us/financial-institutions) — `en`, 38 tokens, 0 env hits
14. [https://op.fi/en/op-financial-group/about-us/historical-foundation](https://op.fi/en/op-financial-group/about-us/historical-foundation) — `en`, 36 tokens, 0 env hits
15. [https://op.fi/en/op-financial-group/about-us/foundations](https://op.fi/en/op-financial-group/about-us/foundations) — `en`, 36 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `sustainability` × 3
- `energy` × 3
- `emissions` × 2
- `energy-efficient` × 1
- `waste` × 1
- `air` × 1
- `environmental` × 1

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
