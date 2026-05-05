# Word Count Report: https://www.addvita.net

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,583
- **env_word_count:** 45
- **env_orientation_raw:** 0.52%

## Multi-language alternates declared by site

- `en` → [https://addvita.net/](https://addvita.net/)

## Sources cited (pages crawled)

1. [https://addvita.net/](https://addvita.net/) — `en`, 342 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://addvita.net/about-us](https://addvita.net/about-us) — `en`, 627 tokens, 7 env hits — keywords: `sustainable`×4, `preserving`×1, `sustainability`×1, `preserve`×1
3. [https://addvita.net/?page_id=533](https://addvita.net/?page_id=533) — `en`, 361 tokens, 3 env hits — keywords: `environment`×1, `sustainability`×1, `sustainable`×1
4. [https://addvita.net/?page_id=1169](https://addvita.net/?page_id=1169) — `en`, 984 tokens, 8 env hits — keywords: `sustainable`×4, `sustainability`×2, `preserves`×1, `preserve`×1
5. [https://addvita.net/?page_id=13](https://addvita.net/?page_id=13) — `en`, 627 tokens, 7 env hits — keywords: `sustainable`×4, `preserving`×1, `sustainability`×1, `preserve`×1
6. [https://addvita.net/?page_id=556](https://addvita.net/?page_id=556) — `en`, 853 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://addvita.net/acquisitions](https://addvita.net/acquisitions) — `en`, 984 tokens, 8 env hits — keywords: `sustainable`×4, `sustainability`×2, `preserves`×1, `preserve`×1
8. [https://addvita.net/?page_id=554](https://addvita.net/?page_id=554) — `en`, 1,099 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://addvita.net/cdn-cgi/l/email-protection](https://addvita.net/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
10. [https://addvita.net/?page_id=23](https://addvita.net/?page_id=23) — `en`, 105 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://addvita.net/?page_id=1840](https://addvita.net/?page_id=1840) — `en`, 1,156 tokens, 3 env hits — keywords: `sustainable`×3
12. [https://addvita.net/about-addvita](https://addvita.net/about-addvita) — `?`, 0 tokens, 0 env hits
13. [https://addvita.net/team](https://addvita.net/team) — `en`, 1,156 tokens, 3 env hits — keywords: `sustainable`×3
14. [https://addvita.net/?page_id=551](https://addvita.net/?page_id=551) — `en`, 83 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://addvita.net/newsroom](https://addvita.net/newsroom) — `en`, 206 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 29
- `sustainability` × 7
- `preserve` × 4
- `preserving` × 2
- `preserves` × 2
- `environment` × 1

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
