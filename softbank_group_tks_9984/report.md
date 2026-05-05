# Word Count Report: https://www.group.softbank

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja, en (primary: `ja`)
- **translated:** 0
- **total_word_count:** 1,024
- **env_word_count:** 10
- **env_orientation_raw:** 0.98%

## Multi-language alternates declared by site

- `ja` → [https://group.softbank/](https://group.softbank/)
- `en` → [https://group.softbank/en/](https://group.softbank/en/)

## Sources cited (pages crawled)

1. [https://group.softbank/](https://group.softbank/) — `ja`, 126 tokens, 1 env hits — keywords: `energy`×1
2. [https://group.softbank/sustainability/governance](https://group.softbank/sustainability/governance) — `ja`, 5 tokens, 0 env hits
3. [https://group.softbank/sustainability/gri](https://group.softbank/sustainability/gri) — `ja`, 229 tokens, 0 env hits
4. [https://group.softbank/sustainability/mission](https://group.softbank/sustainability/mission) — `ja`, 40 tokens, 0 env hits
5. [https://group.softbank/about/officer](https://group.softbank/about/officer) — `ja`, 53 tokens, 0 env hits
6. [https://group.softbank/sustainability/report](https://group.softbank/sustainability/report) — `ja`, 69 tokens, 0 env hits
7. [https://group.softbank/about/profile](https://group.softbank/about/profile) — `ja`, 4 tokens, 0 env hits
8. [https://group.softbank/sustainability/news](https://group.softbank/sustainability/news) — `ja`, 40 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://group.softbank/sustainability/editorial-policy](https://group.softbank/sustainability/editorial-policy) — `ja`, 19 tokens, 0 env hits
10. [https://group.softbank/about/corporate_governance](https://group.softbank/about/corporate_governance) — `ja`, 19 tokens, 0 env hits
11. [https://group.softbank/sustainability/sustainability_investment](https://group.softbank/sustainability/sustainability_investment) — `ja`, 33 tokens, 4 env hits — keywords: `energy`×4
12. [https://group.softbank/about](https://group.softbank/about) — `ja`, 10 tokens, 0 env hits
13. [https://group.softbank/sustainability/stakeholder](https://group.softbank/sustainability/stakeholder) — `ja`, 12 tokens, 0 env hits
14. [https://group.softbank/about/compliance](https://group.softbank/about/compliance) — `ja`, 25 tokens, 0 env hits
15. [https://group.softbank/sustainability/environment](https://group.softbank/sustainability/environment) — `ja`, 340 tokens, 4 env hits — keywords: `climate`×3, `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `climate` × 3
- `sustainability` × 1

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
