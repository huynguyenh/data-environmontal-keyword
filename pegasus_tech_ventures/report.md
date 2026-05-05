# Word Count Report: https://www.pegasustechventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,786
- **env_word_count:** 3
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://www.pegasustechventures.com/](https://www.pegasustechventures.com/)
- `ja` → [https://ja.pegasustechventures.com/](https://ja.pegasustechventures.com/)

## Sources cited (pages crawled)

1. [https://pegasustechventures.com/](https://pegasustechventures.com/) — `en`, 451 tokens, 0 env hits
2. [https://pegasustechventures.com/about-us](https://pegasustechventures.com/about-us) — `en`, 482 tokens, 0 env hits
3. [https://pegasustechventures.com/airbnb](https://pegasustechventures.com/airbnb) — `en`, 41 tokens, 0 env hits
4. [https://pegasustechventures.com/our-team](https://pegasustechventures.com/our-team) — `en`, 110 tokens, 0 env hits
5. [https://pegasustechventures.com/openai](https://pegasustechventures.com/openai) — `en`, 51 tokens, 0 env hits
6. [https://pegasustechventures.com/news](https://pegasustechventures.com/news) — `en`, 1,602 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://pegasustechventures.com/sofi](https://pegasustechventures.com/sofi) — `en`, 39 tokens, 0 env hits
8. [https://pegasustechventures.com/post/corporations-have-been-outsourcing-their-venture-investing-to-pegasus-tech-ventures](https://pegasustechventures.com/post/corporations-have-been-outsourcing-their-venture-investing-to-pegasus-tech-ventures) — `en`, 66 tokens, 0 env hits
9. [https://pegasustechventures.com/twitter](https://pegasustechventures.com/twitter) — `en`, 59 tokens, 0 env hits
10. [https://pegasustechventures.com/portfolio](https://pegasustechventures.com/portfolio) — `en`, 31 tokens, 1 env hits — keywords: `energy`×1
11. [https://pegasustechventures.com/anthropic](https://pegasustechventures.com/anthropic) — `en`, 43 tokens, 0 env hits
12. [https://pegasustechventures.com/pegasus-advisors](https://pegasustechventures.com/pegasus-advisors) — `en`, 168 tokens, 0 env hits
13. [https://pegasustechventures.com/harvard-accelerator](https://pegasustechventures.com/harvard-accelerator) — `en`, 471 tokens, 0 env hits
14. [https://pegasustechventures.com/space-x](https://pegasustechventures.com/space-x) — `en`, 40 tokens, 0 env hits
15. [https://pegasustechventures.com/ptvu](https://pegasustechventures.com/ptvu) — `en`, 132 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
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
