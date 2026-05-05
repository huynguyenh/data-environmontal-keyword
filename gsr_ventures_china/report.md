# Word Count Report: https://www.gsrventureschina.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** zh-cn
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 936
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://gsrventuresus.com](https://gsrventuresus.com)
- `zh` → [https://gsrventureschina.com](https://gsrventureschina.com)

## Sources cited (pages crawled)

1. [https://gsrventureschina.com/](https://gsrventureschina.com/) — `zh-cn`, 46 tokens, 0 env hits
2. [https://gsrventureschina.com/about](https://gsrventureschina.com/about) — `zh-cn`, 30 tokens, 0 env hits
3. [https://gsrventureschina.com/details/ele-me](https://gsrventureschina.com/details/ele-me) — `zh-cn`, 32 tokens, 0 env hits
4. [https://gsrventureschina.com/details/didi-chuxing](https://gsrventureschina.com/details/didi-chuxing) — `zh-cn`, 30 tokens, 0 env hits
5. [https://gsrventureschina.com/news](https://gsrventureschina.com/news) — `zh-cn`, 332 tokens, 0 env hits
6. [https://gsrventureschina.com/team](https://gsrventureschina.com/team) — `zh-cn`, 27 tokens, 0 env hits
7. [https://gsrventureschina.com/details/qunar](https://gsrventureschina.com/details/qunar) — `zh-cn`, 29 tokens, 0 env hits
8. [https://gsrventureschina.com/portfolio-3](https://gsrventureschina.com/portfolio-3) — `vi`, 98 tokens, 0 env hits
9. [https://gsrventureschina.com/details/xiaohongshu](https://gsrventureschina.com/details/xiaohongshu) — `zh-cn`, 27 tokens, 0 env hits
10. [https://gsrventureschina.com/details/allen-zhu](https://gsrventureschina.com/details/allen-zhu) — `zh-cn`, 52 tokens, 0 env hits
11. [https://gsrventureschina.com/?post_type=project&p=145](https://gsrventureschina.com/?post_type=project&p=145) — `?`, 0 tokens, 0 env hits
12. [https://gsrventureschina.com/details/carla-newell](https://gsrventureschina.com/details/carla-newell) — `mixed`, 56 tokens, 0 env hits
13. [https://gsrventureschina.com/details/james-ding](https://gsrventureschina.com/details/james-ding) — `mixed`, 88 tokens, 0 env hits
14. [https://gsrventureschina.com/details/richard-lim](https://gsrventureschina.com/details/richard-lim) — `zh-cn`, 62 tokens, 0 env hits
15. [https://gsrventureschina.com/details/ryann-yap](https://gsrventureschina.com/details/ryann-yap) — `zh-cn`, 27 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
