# Word Count Report: https://www.coralcap.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** mixed
- **languages_available:** ja, en (primary: `ja`)
- **translated:** 0
- **total_word_count:** 2,064
- **env_word_count:** 4
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `ja` → [https://www.coralcap.co/](https://www.coralcap.co/)
- `en` → [https://www.coralcap.co/?lang=en](https://www.coralcap.co/?lang=en)

## Sources cited (pages crawled)

1. [https://coralcap.co/](https://coralcap.co/) — `ja`, 271 tokens, 0 env hits
2. [https://coralcap.co/the-ecosystem-vc](https://coralcap.co/the-ecosystem-vc) — `ja`, 211 tokens, 0 env hits
3. [https://coralcap.co/portfolio](https://coralcap.co/portfolio) — `en`, 9 tokens, 0 env hits
4. [https://coralcap.co/insights](https://coralcap.co/insights) — `ja`, 148 tokens, 0 env hits
5. [https://coralcap.co/2026/01/stop-talking-about-japans-fertility-rate](https://coralcap.co/2026/01/stop-talking-about-japans-fertility-rate) — `ja`, 236 tokens, 0 env hits
6. [https://coralcap.co/2026/02/if-the-us-wants-robots-they-need-japan](https://coralcap.co/2026/02/if-the-us-wants-robots-they-need-japan) — `ja`, 152 tokens, 0 env hits
7. [https://coralcap.co/2026/01/coral-capitals-2026-thesis](https://coralcap.co/2026/01/coral-capitals-2026-thesis) — `ja`, 86 tokens, 0 env hits
8. [https://coralcap.co/2026/04/japans-apollo-moment-diamond-semiconductors](https://coralcap.co/2026/04/japans-apollo-moment-diamond-semiconductors) — `ja`, 124 tokens, 0 env hits
9. [https://coralcap.co/team](https://coralcap.co/team) — `en`, 82 tokens, 0 env hits
10. [https://coralcap.co/members-only](https://coralcap.co/members-only) — `?`, 0 tokens, 0 env hits
11. [https://coralcap.co/insights?category=article](https://coralcap.co/insights?category=article) — `ja`, 127 tokens, 0 env hits
12. [https://coralcap.co/?lang=en](https://coralcap.co/?lang=en) — `en`, 353 tokens, 4 env hits — keywords: `solar`×2, `energy`×2
13. [https://coralcap.co/harassment-policy](https://coralcap.co/harassment-policy) — `ja`, 15 tokens, 0 env hits
14. [https://coralcap.co/coral-careers](https://coralcap.co/coral-careers) — `ja`, 77 tokens, 0 env hits
15. [https://coralcap.co/j-kiss](https://coralcap.co/j-kiss) — `ja`, 173 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `solar` × 2
- `energy` × 2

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
