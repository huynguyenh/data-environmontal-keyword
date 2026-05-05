# Word Count Report: https://www.10ximpact.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,659
- **env_word_count:** 3
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://10ximpact.co/](https://10ximpact.co/)

## Sources cited (pages crawled)

1. [https://10ximpact.co/](https://10ximpact.co/) — `en`, 228 tokens, 0 env hits
2. [https://10ximpact.co/lets-chat](https://10ximpact.co/lets-chat) — `mixed`, 5 tokens, 0 env hits
3. [https://10ximpact.co/blog](https://10ximpact.co/blog) — `en`, 266 tokens, 0 env hits
4. [https://10ximpact.co/about-us](https://10ximpact.co/about-us) — `en`, 395 tokens, 0 env hits
5. [https://10ximpact.co/how-we-help](https://10ximpact.co/how-we-help) — `?`, 0 tokens, 0 env hits
6. [https://10ximpact.co/partner-with-us](https://10ximpact.co/partner-with-us) — `en`, 86 tokens, 0 env hits
7. [https://10ximpact.co/portfolio](https://10ximpact.co/portfolio) — `en`, 293 tokens, 0 env hits
8. [https://10ximpact.co/blog-1](https://10ximpact.co/blog-1) — `en`, 203 tokens, 0 env hits
9. [https://10ximpact.co/blog-1/trilogy-education-the-fastest-growing-edtech-company-in-history](https://10ximpact.co/blog-1/trilogy-education-the-fastest-growing-edtech-company-in-history) — `en`, 252 tokens, 0 env hits
10. [https://10ximpact.co/blog-1/mission-possible-three-tips-for-maintaining-focus-through-growth-and-scale](https://10ximpact.co/blog-1/mission-possible-three-tips-for-maintaining-focus-through-growth-and-scale) — `en`, 862 tokens, 0 env hits
11. [https://10ximpact.co/blog-1/10x-invest-in-mentor-collective-technology-platform-powering-university-mentorship-programs-across-the-country](https://10ximpact.co/blog-1/10x-invest-in-mentor-collective-technology-platform-powering-university-mentorship-programs-across-the-country) — `en`, 216 tokens, 0 env hits
12. [https://10ximpact.co/blog-1/verto-education-raises-63-million-seed-round-to-bring-more-college-students-abroad](https://10ximpact.co/blog-1/verto-education-raises-63-million-seed-round-to-bring-more-college-students-abroad) — `en`, 722 tokens, 3 env hits — keywords: `environmental`×2, `environment`×1
13. [https://10ximpact.co/introduction](https://10ximpact.co/introduction) — `en`, 52 tokens, 0 env hits
14. [https://10ximpact.co/what-we-do-1](https://10ximpact.co/what-we-do-1) — `en`, 73 tokens, 0 env hits
15. [https://10ximpact.co/introduction-1](https://10ximpact.co/introduction-1) — `en`, 6 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 2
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
