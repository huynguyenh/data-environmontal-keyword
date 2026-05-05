# Word Count Report: https://www.chrisyeh.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,452
- **env_word_count:** 10
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://chrisyeh.com/](https://chrisyeh.com/)

## Sources cited (pages crawled)

1. [https://chrisyeh.com/](https://chrisyeh.com/) — `en`, 120 tokens, 0 env hits
2. [https://chrisyeh.com/about](https://chrisyeh.com/about) — `en`, 202 tokens, 0 env hits
3. [https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html](https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html) — `en`, 471 tokens, 2 env hits — keywords: `wasting`×1, `energy`×1
4. [https://chrisyeh.com/2025/08/what-ai-covers-of-kpop-demon-hunters-songs-teach-us-about-ai.html](https://chrisyeh.com/2025/08/what-ai-covers-of-kpop-demon-hunters-songs-teach-us-about-ai.html) — `en`, 541 tokens, 0 env hits
5. [https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html?replytocom=1861](https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html?replytocom=1861) — `en`, 473 tokens, 2 env hits — keywords: `wasting`×1, `energy`×1
6. [https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html?replytocom=1869](https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html?replytocom=1869) — `en`, 473 tokens, 2 env hits — keywords: `wasting`×1, `energy`×1
7. [https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html?replytocom=11461](https://chrisyeh.com/2009/09/if-startup-success-is-all-about-luck.html?replytocom=11461) — `en`, 473 tokens, 2 env hits — keywords: `wasting`×1, `energy`×1
8. [https://chrisyeh.com/books](https://chrisyeh.com/books) — `en`, 318 tokens, 1 env hits — keywords: `environment`×1
9. [https://chrisyeh.com/press](https://chrisyeh.com/press) — `en`, 147 tokens, 0 env hits
10. [https://chrisyeh.com/speaking](https://chrisyeh.com/speaking) — `en`, 711 tokens, 0 env hits
11. [https://chrisyeh.com/blog](https://chrisyeh.com/blog) — `en`, 658 tokens, 1 env hits — keywords: `natural`×1
12. [https://chrisyeh.com/2026/04/use-ai-for-productivity-not-for-feeling-productive.html](https://chrisyeh.com/2026/04/use-ai-for-productivity-not-for-feeling-productive.html) — `en`, 865 tokens, 0 env hits
13. [https://chrisyeh.com/sitemap-1.xml](https://chrisyeh.com/sitemap-1.xml) — `?`, 0 tokens, 0 env hits
14. [https://chrisyeh.com/sitemap-2.xml](https://chrisyeh.com/sitemap-2.xml) — `?`, 0 tokens, 0 env hits
15. [https://chrisyeh.com/sitemap-3.xml](https://chrisyeh.com/sitemap-3.xml) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `wasting` × 4
- `energy` × 4
- `environment` × 1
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
