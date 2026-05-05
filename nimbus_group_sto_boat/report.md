# Word Count Report: https://www.nimbusgroup.se

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** sv
- **languages_available:** sv (primary: `sv`)
- **translated:** 0
- **total_word_count:** 4,794
- **env_word_count:** 33
- **env_orientation_raw:** 0.69%

## Multi-language alternates declared by site

- `sv` → [https://nimbusgroup.se/sv](https://nimbusgroup.se/sv)

## Sources cited (pages crawled)

1. [https://nimbusgroup.se/sv](https://nimbusgroup.se/sv) — `sv`, 430 tokens, 0 env hits
2. [https://nimbusgroup.se/sv/vision-och-mission](https://nimbusgroup.se/sv/vision-och-mission) — `sv`, 125 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://nimbusgroup.se/sv/section/foretradesemission-2024](https://nimbusgroup.se/sv/section/foretradesemission-2024) — `sv`, 68 tokens, 0 env hits
4. [https://nimbusgroup.se/en/vision-and-mission](https://nimbusgroup.se/en/vision-and-mission) — `en`, 106 tokens, 4 env hits — keywords: `sustainable`×2, `environmental`×1, `water`×1
5. [https://nimbusgroup.se/en/section/about-nimbus-group](https://nimbusgroup.se/en/section/about-nimbus-group) — `en`, 282 tokens, 0 env hits
6. [https://nimbusgroup.se/en/sustainability](https://nimbusgroup.se/en/sustainability) — `en`, 356 tokens, 24 env hits — keywords: `sustainability`×10, `environment`×3, `environmental`×3, `environmentally`×2, `sustainable`×2, `water`×1, `recycle`×1, `recycling`×1, `waste`×1
7. [https://nimbusgroup.se/sv/ersattning](https://nimbusgroup.se/sv/ersattning) — `sv`, 169 tokens, 0 env hits
8. [https://nimbusgroup.se/sv/rapporter-och-presentationer](https://nimbusgroup.se/sv/rapporter-och-presentationer) — `sv`, 463 tokens, 0 env hits
9. [https://nimbusgroup.se/sv/historik](https://nimbusgroup.se/sv/historik) — `sv`, 726 tokens, 0 env hits
10. [https://nimbusgroup.se/sv/nimbus-group-forsta-kvartalet-2026](https://nimbusgroup.se/sv/nimbus-group-forsta-kvartalet-2026) — `sv`, 890 tokens, 0 env hits
11. [https://nimbusgroup.se/sv/nimbus-group-publicerar-arsredovisning-och-hallbarhetsrapport-3](https://nimbusgroup.se/sv/nimbus-group-publicerar-arsredovisning-och-hallbarhetsrapport-3) — `sv`, 347 tokens, 0 env hits
12. [https://nimbusgroup.se/en/nimbus-group-publishes-annual-report-and-sustainability-report-3](https://nimbusgroup.se/en/nimbus-group-publishes-annual-report-and-sustainability-report-3) — `en`, 352 tokens, 4 env hits — keywords: `sustainability`×4
13. [https://nimbusgroup.se/sv/event/q3-2026](https://nimbusgroup.se/sv/event/q3-2026) — `sv`, 95 tokens, 0 env hits
14. [https://nimbusgroup.se/sv/section/investerare](https://nimbusgroup.se/sv/section/investerare) — `sv`, 208 tokens, 0 env hits
15. [https://nimbusgroup.se/sv/varumarken](https://nimbusgroup.se/sv/varumarken) — `sv`, 177 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 14
- `sustainable` × 5
- `environmental` × 4
- `environment` × 3
- `water` × 2
- `environmentally` × 2
- `recycle` × 1
- `recycling` × 1
- `waste` × 1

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
