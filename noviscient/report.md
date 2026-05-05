# Word Count Report: https://www.noviscient.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,097
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://noviscient.com/](https://noviscient.com/) — `en`, 1,662 tokens, 0 env hits
2. [https://noviscient.com/blog](https://noviscient.com/blog) — `en`, 643 tokens, 0 env hits
3. [https://noviscient.com/alpha-partner](https://noviscient.com/alpha-partner) — `en`, 598 tokens, 2 env hits — keywords: `environment`×2
4. [https://noviscient.com/blog?00adfdda_page=2](https://noviscient.com/blog?00adfdda_page=2) — `en`, 948 tokens, 0 env hits
5. [https://noviscient.com/blog?00adfdda_page=1](https://noviscient.com/blog?00adfdda_page=1) — `en`, 643 tokens, 0 env hits
6. [https://noviscient.com/blog?00adfdda_page=3](https://noviscient.com/blog?00adfdda_page=3) — `en`, 220 tokens, 0 env hits
7. [https://noviscient.com/blog/fairlight-capital-partners-takes-strategic-stake-in-noviscient](https://noviscient.com/blog/fairlight-capital-partners-takes-strategic-stake-in-noviscient) — `en`, 526 tokens, 0 env hits
8. [https://noviscient.com/tags/fintech](https://noviscient.com/tags/fintech) — `en`, 451 tokens, 0 env hits
9. [https://noviscient.com/tags/fund](https://noviscient.com/tags/fund) — `en`, 316 tokens, 0 env hits
10. [https://noviscient.com/blog/real-time-information-and-transparency-through-digital-solutions](https://noviscient.com/blog/real-time-information-and-transparency-through-digital-solutions) — `en`, 596 tokens, 0 env hits
11. [https://noviscient.com/blog/navigating-investment-strategies-seeking-alpha-or-embracing-beta](https://noviscient.com/blog/navigating-investment-strategies-seeking-alpha-or-embracing-beta) — `en`, 697 tokens, 1 env hits — keywords: `climate`×1
12. [https://noviscient.com/tags/alpha](https://noviscient.com/tags/alpha) — `en`, 368 tokens, 0 env hits
13. [https://noviscient.com/tags/investor](https://noviscient.com/tags/investor) — `en`, 114 tokens, 0 env hits
14. [https://noviscient.com/tags/pure-alpha](https://noviscient.com/tags/pure-alpha) — `en`, 167 tokens, 0 env hits
15. [https://noviscient.com/tags/hedge](https://noviscient.com/tags/hedge) — `en`, 148 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `climate` × 1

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
