# Word Count Report: https://www.ngc.fund

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 5,900
- **env_word_count:** 12
- **env_orientation_raw:** 0.20%

## Sources cited (pages crawled)

1. [https://ngc.fund/](https://ngc.fund/) — `en`, 38 tokens, 0 env hits
2. [https://ngc.fund/about-ngc](https://ngc.fund/about-ngc) — `en`, 358 tokens, 0 env hits
3. [https://ngc.fund/portfolio](https://ngc.fund/portfolio) — `en`, 48 tokens, 0 env hits
4. [https://ngc.fund/research](https://ngc.fund/research) — `en`, 409 tokens, 3 env hits — keywords: `sustainable`×3
5. [https://ngc.fund/post/institutional-perspective-sustainable-gamefi](https://ngc.fund/post/institutional-perspective-sustainable-gamefi) — `en`, 1,547 tokens, 6 env hits — keywords: `water`×3, `sustainability`×2, `sustainable`×1
6. [https://ngc.fund/team](https://ngc.fund/team) — `en`, 1,302 tokens, 0 env hits
7. [https://ngc.fund/post/opside-a-game-changing-rollup-as-a-service](https://ngc.fund/post/opside-a-game-changing-rollup-as-a-service) — `en`, 860 tokens, 0 env hits
8. [https://ngc.fund/access-denied](https://ngc.fund/access-denied) — `en`, 18 tokens, 0 env hits
9. [https://ngc.fund/log-in](https://ngc.fund/log-in) — `en`, 20 tokens, 0 env hits
10. [https://ngc.fund/reset-password](https://ngc.fund/reset-password) — `en`, 43 tokens, 0 env hits
11. [https://ngc.fund/sign-up](https://ngc.fund/sign-up) — `en`, 52 tokens, 0 env hits
12. [https://ngc.fund/update-password](https://ngc.fund/update-password) — `en`, 40 tokens, 0 env hits
13. [https://ngc.fund/user-account](https://ngc.fund/user-account) — `en`, 20 tokens, 0 env hits
14. [https://ngc.fund/post/rwas-should-we-invest-at-this-time](https://ngc.fund/post/rwas-should-we-invest-at-this-time) — `en`, 697 tokens, 2 env hits — keywords: `carbon`×1, `environment`×1
15. [https://ngc.fund/post/convergence-a-new-governance-paradigm-in-defi](https://ngc.fund/post/convergence-a-new-governance-paradigm-in-defi) — `en`, 448 tokens, 1 env hits — keywords: `emissions`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `water` × 3
- `sustainability` × 2
- `carbon` × 1
- `environment` × 1
- `emissions` × 1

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
