# Word Count Report: https://www.originventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,453
- **env_word_count:** 30
- **env_orientation_raw:** 0.55%

## Multi-language alternates declared by site

- `en` → [https://originventures.com/](https://originventures.com/)

## Sources cited (pages crawled)

1. [https://originventures.com/](https://originventures.com/) — `en`, 322 tokens, 1 env hits — keywords: `energy`×1
2. [https://originventures.com/values](https://originventures.com/values) — `en`, 266 tokens, 0 env hits
3. [https://originventures.com/team](https://originventures.com/team) — `en`, 68 tokens, 0 env hits
4. [https://originventures.com/thesis](https://originventures.com/thesis) — `en`, 206 tokens, 1 env hits — keywords: `energy`×1
5. [https://originventures.com/blog](https://originventures.com/blog) — `en`, 361 tokens, 1 env hits — keywords: `energy`×1
6. [https://originventures.com/portfolio](https://originventures.com/portfolio) — `en`, 801 tokens, 6 env hits — keywords: `energy`×5, `solar`×1
7. [https://originventures.com/home](https://originventures.com/home) — `en`, 322 tokens, 1 env hits — keywords: `energy`×1
8. [https://originventures.com/javascript-files](https://originventures.com/javascript-files) — `ca`, 7 tokens, 0 env hits
9. [https://originventures.com/blog?offset=1673998885360](https://originventures.com/blog?offset=1673998885360) — `en`, 552 tokens, 0 env hits
10. [https://originventures.com/blog/why-we-invested-in-intalus](https://originventures.com/blog/why-we-invested-in-intalus) — `en`, 711 tokens, 8 env hits — keywords: `energy`×5, `environments`×1, `environmental`×1, `toxic`×1
11. [https://originventures.com/blog?author=6320f6970bce1755024004cb](https://originventures.com/blog?author=6320f6970bce1755024004cb) — `en`, 320 tokens, 1 env hits — keywords: `energy`×1
12. [https://originventures.com/blog/the-invisible-battlefield-rf-sensing-and-the-new-frontier-of-security](https://originventures.com/blog/the-invisible-battlefield-rf-sensing-and-the-new-frontier-of-security) — `en`, 444 tokens, 2 env hits — keywords: `environment`×1, `air`×1
13. [https://originventures.com/blog/ending-ais-hardware-lock-in-the-key-to-our-investment-in-lemurian-labs](https://originventures.com/blog/ending-ais-hardware-lock-in-the-key-to-our-investment-in-lemurian-labs) — `en`, 373 tokens, 4 env hits — keywords: `energy`×2, `sustainability`×1, `sustainable`×1
14. [https://originventures.com/blog?author=631b74480f51ff432ada866d](https://originventures.com/blog?author=631b74480f51ff432ada866d) — `en`, 323 tokens, 0 env hits
15. [https://originventures.com/blog/lighting-up-ai-why-we-invested-in-opticore](https://originventures.com/blog/lighting-up-ai-why-we-invested-in-opticore) — `en`, 377 tokens, 5 env hits — keywords: `energy`×5

## Env-word breakdown (matched, in original language)

- `energy` × 22
- `solar` × 1
- `environments` × 1
- `environmental` × 1
- `toxic` × 1
- `environment` × 1
- `air` × 1
- `sustainability` × 1
- `sustainable` × 1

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
