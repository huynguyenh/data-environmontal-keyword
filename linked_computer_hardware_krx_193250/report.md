# Word Count Report: https://www.linkedseoul.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** ko, zh, en (primary: `ko`)
- **translated:** 0
- **total_word_count:** 4,734
- **env_word_count:** 2
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `ko` → [https://www.linkedseoul.com](https://www.linkedseoul.com)
- `zh` → [https://www.linkedseoul.com/?lang=zh-hans](https://www.linkedseoul.com/?lang=zh-hans)
- `en` → [https://www.linkedseoul.com/?lang=en](https://www.linkedseoul.com/?lang=en)

## Sources cited (pages crawled)

1. [https://linkedseoul.com/](https://linkedseoul.com/) — `en`, 207 tokens, 0 env hits
2. [https://linkedseoul.com/ethic](https://linkedseoul.com/ethic) — `ko`, 149 tokens, 0 env hits
3. [https://linkedseoul.com/about](https://linkedseoul.com/about) — `ko`, 302 tokens, 0 env hits
4. [https://linkedseoul.com/ethic?lang=zh-hans](https://linkedseoul.com/ethic?lang=zh-hans) — `vi`, 207 tokens, 0 env hits
5. [https://linkedseoul.com/ethic?lang=en](https://linkedseoul.com/ethic?lang=en) — `en`, 473 tokens, 2 env hits — keywords: `environment`×1, `environmentally`×1
6. [https://linkedseoul.com/about?lang=zh-hans](https://linkedseoul.com/about?lang=zh-hans) — `vi`, 336 tokens, 0 env hits
7. [https://linkedseoul.com/about?lang=en](https://linkedseoul.com/about?lang=en) — `en`, 872 tokens, 0 env hits
8. [https://linkedseoul.com/?lang=en](https://linkedseoul.com/?lang=en) — `en`, 213 tokens, 0 env hits
9. [https://linkedseoul.com/mobile](https://linkedseoul.com/mobile) — `en`, 164 tokens, 0 env hits
10. [https://linkedseoul.com/?lang=zh-hans](https://linkedseoul.com/?lang=zh-hans) — `en`, 207 tokens, 0 env hits
11. [https://linkedseoul.com/pr?uid=331&mod=document](https://linkedseoul.com/pr?uid=331&mod=document) — `mixed`, 320 tokens, 0 env hits
12. [https://linkedseoul.com/vr](https://linkedseoul.com/vr) — `mixed`, 247 tokens, 0 env hits
13. [https://linkedseoul.com/notice?uid=340&mod=document](https://linkedseoul.com/notice?uid=340&mod=document) — `en`, 171 tokens, 0 env hits
14. [https://linkedseoul.com/pr](https://linkedseoul.com/pr) — `vi`, 549 tokens, 0 env hits
15. [https://linkedseoul.com/pr?uid=335&mod=document](https://linkedseoul.com/pr?uid=335&mod=document) — `mixed`, 317 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
- `environmentally` × 1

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
