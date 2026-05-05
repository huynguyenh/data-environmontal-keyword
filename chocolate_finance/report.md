# Word Count Report: https://www.chocolatefinance.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 35,095
- **env_word_count:** 12
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://www.chocolatefinance.com/hk-en](https://www.chocolatefinance.com/hk-en)
- `zh` → [https://www.chocolatefinance.com/hk-zh-hans](https://www.chocolatefinance.com/hk-zh-hans)

## Sources cited (pages crawled)

1. [https://chocolatefinance.com/](https://chocolatefinance.com/) — `en`, 3,937 tokens, 3 env hits — keywords: `environment`×3
2. [https://chocolatefinance.com/about-us](https://chocolatefinance.com/about-us) — `en`, 2,013 tokens, 0 env hits
3. [https://chocolatefinance.com/blog](https://chocolatefinance.com/blog) — `en`, 3,637 tokens, 2 env hits — keywords: `environment`×1, `air`×1
4. [https://chocolatefinance.com/blogs/sdic-investment-protection-singapore](https://chocolatefinance.com/blogs/sdic-investment-protection-singapore) — `en`, 2,374 tokens, 0 env hits
5. [https://chocolatefinance.com/how-it-works](https://chocolatefinance.com/how-it-works) — `en`, 3,116 tokens, 0 env hits
6. [https://chocolatefinance.com/press-statement](https://chocolatefinance.com/press-statement) — `en`, 2,222 tokens, 0 env hits
7. [https://chocolatefinance.com/visa-card](https://chocolatefinance.com/visa-card) — `en`, 2,366 tokens, 0 env hits
8. [https://chocolatefinance.com/cdn-cgi/l/email-protection](https://chocolatefinance.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
9. [https://chocolatefinance.com/in-the-media](https://chocolatefinance.com/in-the-media) — `en`, 928 tokens, 0 env hits
10. [https://chocolatefinance.com/boost-with-usd](https://chocolatefinance.com/boost-with-usd) — `en`, 2,649 tokens, 0 env hits
11. [https://chocolatefinance.com/customer-stories](https://chocolatefinance.com/customer-stories) — `en`, 3,252 tokens, 1 env hits — keywords: `energy`×1
12. [https://chocolatefinance.com/hk-en](https://chocolatefinance.com/hk-en) — `en`, 3,658 tokens, 3 env hits — keywords: `environment`×3
13. [https://chocolatefinance.com/hk-en/about-us](https://chocolatefinance.com/hk-en/about-us) — `en`, 2,791 tokens, 0 env hits
14. [https://chocolatefinance.com/hk-zh-hant](https://chocolatefinance.com/hk-zh-hant) — `en`, 1,529 tokens, 3 env hits — keywords: `environment`×3
15. [https://chocolatefinance.com/hk-zh-hant/about-us](https://chocolatefinance.com/hk-zh-hant/about-us) — `ko`, 623 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 10
- `air` × 1
- `energy` × 1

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
