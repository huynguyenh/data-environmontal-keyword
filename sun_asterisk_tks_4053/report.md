# Word Count Report: https://sun-asterisk.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 1,797
- **env_word_count:** 43
- **env_orientation_raw:** 2.39%

## Multi-language alternates declared by site

- `ja` → [https://sun-asterisk.com/](https://sun-asterisk.com/)

## Sources cited (pages crawled)

1. [https://sun-asterisk.com/](https://sun-asterisk.com/) — `ja`, 138 tokens, 0 env hits
2. [https://sun-asterisk.com/about](https://sun-asterisk.com/about) — `ja`, 301 tokens, 0 env hits
3. [https://sun-asterisk.com/sustainability/environment](https://sun-asterisk.com/sustainability/environment) — `ja`, 130 tokens, 4 env hits — keywords: `sustainability`×3, `environment`×1
4. [https://sun-asterisk.com/sustainability](https://sun-asterisk.com/sustainability) — `ja`, 35 tokens, 6 env hits — keywords: `sustainability`×3, `environment`×2, `sustainable`×1
5. [https://sun-asterisk.com/sustainability/materiality](https://sun-asterisk.com/sustainability/materiality) — `ja`, 60 tokens, 3 env hits — keywords: `sustainability`×3
6. [https://sun-asterisk.com/sustainability/community](https://sun-asterisk.com/sustainability/community) — `ja`, 89 tokens, 3 env hits — keywords: `sustainability`×3
7. [https://sun-asterisk.com/sustainability/corporate-governance](https://sun-asterisk.com/sustainability/corporate-governance) — `ja`, 167 tokens, 3 env hits — keywords: `sustainability`×3
8. [https://sun-asterisk.com/sustainability/dx-value-co-creation](https://sun-asterisk.com/sustainability/dx-value-co-creation) — `ja`, 148 tokens, 3 env hits — keywords: `sustainability`×3
9. [https://sun-asterisk.com/sustainability/talent-team](https://sun-asterisk.com/sustainability/talent-team) — `ja`, 118 tokens, 3 env hits — keywords: `sustainability`×3
10. [https://sun-asterisk.com/sustainability/materiality-2](https://sun-asterisk.com/sustainability/materiality-2) — `ja`, 38 tokens, 3 env hits — keywords: `sustainability`×3
11. [https://sun-asterisk.com/sustainability/materiality-3](https://sun-asterisk.com/sustainability/materiality-3) — `ja`, 38 tokens, 3 env hits — keywords: `sustainability`×3
12. [https://sun-asterisk.com/sustainability/dx-value-co-creation-2](https://sun-asterisk.com/sustainability/dx-value-co-creation-2) — `ja`, 176 tokens, 3 env hits — keywords: `sustainability`×3
13. [https://sun-asterisk.com/sustainability/dx-value-co-creation-3](https://sun-asterisk.com/sustainability/dx-value-co-creation-3) — `ja`, 121 tokens, 3 env hits — keywords: `sustainability`×3
14. [https://sun-asterisk.com/sustainability/talent-team-2](https://sun-asterisk.com/sustainability/talent-team-2) — `ja`, 184 tokens, 3 env hits — keywords: `sustainability`×3
15. [https://sun-asterisk.com/sustainability/corporate-governance-2](https://sun-asterisk.com/sustainability/corporate-governance-2) — `ja`, 54 tokens, 3 env hits — keywords: `sustainability`×3

## Env-word breakdown (matched, in original language)

- `sustainability` × 39
- `environment` × 3
- `sustainable` × 1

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
