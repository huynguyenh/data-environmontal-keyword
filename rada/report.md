# Word Count Report: https://www.rada.ac.uk

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 29,323
- **env_word_count:** 15
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://rada.ac.uk/](https://rada.ac.uk/)

## Sources cited (pages crawled)

1. [https://rada.ac.uk/](https://rada.ac.uk/) — `en`, 810 tokens, 1 env hits — keywords: `water`×1
2. [https://rada.ac.uk/about-us](https://rada.ac.uk/about-us) — `en`, 300 tokens, 0 env hits
3. [https://rada.ac.uk/about-us/regulations-and-policies](https://rada.ac.uk/about-us/regulations-and-policies) — `en`, 751 tokens, 2 env hits — keywords: `environment`×2
4. [https://rada.ac.uk/about-us/news-and-press/jessie-buckley-wins-best-actress-oscar-for-hamnet](https://rada.ac.uk/about-us/news-and-press/jessie-buckley-wins-best-actress-oscar-for-hamnet) — `en`, 338 tokens, 0 env hits
5. [https://rada.ac.uk/about-us/news-and-press](https://rada.ac.uk/about-us/news-and-press) — `en`, 15,798 tokens, 4 env hits — keywords: `water`×2, `environments`×1, `environment`×1
6. [https://rada.ac.uk/about-us/news-and-press/rada-graduate-miriam-dheva-aksorn-named-linbury-prize-recipient](https://rada.ac.uk/about-us/news-and-press/rada-graduate-miriam-dheva-aksorn-named-linbury-prize-recipient) — `en`, 283 tokens, 0 env hits
7. [https://rada.ac.uk/about-us/venue-hire](https://rada.ac.uk/about-us/venue-hire) — `en`, 175 tokens, 0 env hits
8. [https://rada.ac.uk/about-us/library](https://rada.ac.uk/about-us/library) — `en`, 251 tokens, 0 env hits
9. [https://rada.ac.uk/about-us/burnt-cafe](https://rada.ac.uk/about-us/burnt-cafe) — `en`, 137 tokens, 0 env hits
10. [https://rada.ac.uk/about-us/news-and-press/rada-partners-with-nida-and-australia-house-on-panel-featuring-cate-blanchett-kip-williams-suzie-miller-and-david-harewood](https://rada.ac.uk/about-us/news-and-press/rada-partners-with-nida-and-australia-house-on-panel-featuring-cate-blanchett-kip-williams-suzie-miller-and-david-harewood) — `en`, 252 tokens, 0 env hits
11. [https://rada.ac.uk/about-us/rada-through-archive-120](https://rada.ac.uk/about-us/rada-through-archive-120) — `en`, 3,292 tokens, 3 env hits — keywords: `air`×2, `natural`×1
12. [https://rada.ac.uk/about-us/governance-advisors/about-us](https://rada.ac.uk/about-us/governance-advisors/about-us) — `en`, 365 tokens, 0 env hits
13. [https://rada.ac.uk/about-us/equality-diversity-and-inclusion-rada-about](https://rada.ac.uk/about-us/equality-diversity-and-inclusion-rada-about) — `en`, 1,401 tokens, 4 env hits — keywords: `environment`×4
14. [https://rada.ac.uk/about-us/graduates](https://rada.ac.uk/about-us/graduates) — `en`, 305 tokens, 0 env hits
15. [https://rada.ac.uk/about-us/blogs](https://rada.ac.uk/about-us/blogs) — `en`, 4,865 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 8
- `water` × 3
- `air` × 2
- `environments` × 1
- `natural` × 1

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
