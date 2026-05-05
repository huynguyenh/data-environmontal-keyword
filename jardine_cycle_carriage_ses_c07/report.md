# Word Count Report: https://www.jcclgroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,488
- **env_word_count:** 83
- **env_orientation_raw:** 1.11%

## Multi-language alternates declared by site

- `en` → [https://www.jcclgroup.com/](https://www.jcclgroup.com/)

## Sources cited (pages crawled)

1. [https://jcclgroup.com/](https://jcclgroup.com/) — `en`, 265 tokens, 3 env hits — keywords: `sustainability`×3
2. [https://jcclgroup.com/about-us/board-of-directors](https://jcclgroup.com/about-us/board-of-directors) — `en`, 1,827 tokens, 2 env hits — keywords: `energy`×1, `environmental`×1
3. [https://jcclgroup.com/sustainability/biodiversity](https://jcclgroup.com/sustainability/biodiversity) — `en`, 549 tokens, 12 env hits — keywords: `conservation`×6, `environmental`×2, `preservation`×1, `environment`×1, `carbon`×1, `sustainability`×1
4. [https://jcclgroup.com/sustainability/policies-statements](https://jcclgroup.com/sustainability/policies-statements) — `en`, 76 tokens, 2 env hits — keywords: `climate`×1, `sustainability`×1
5. [https://jcclgroup.com/about-us/awards](https://jcclgroup.com/about-us/awards) — `en`, 259 tokens, 0 env hits
6. [https://jcclgroup.com/about-us](https://jcclgroup.com/about-us) — `en`, 85 tokens, 0 env hits
7. [https://jcclgroup.com/sustainability](https://jcclgroup.com/sustainability) — `en`, 386 tokens, 20 env hits — keywords: `sustainability`×16, `sustainable`×3, `environmental`×1
8. [https://jcclgroup.com/sustainability/social-impact](https://jcclgroup.com/sustainability/social-impact) — `en`, 196 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://jcclgroup.com/sustainability/climate-action](https://jcclgroup.com/sustainability/climate-action) — `en`, 443 tokens, 22 env hits — keywords: `climate`×9, `energy`×4, `emissions`×4, `sustainability`×2, `environmental`×2, `sustainable`×1
10. [https://jcclgroup.com/sustainability/jcc-scholarship](https://jcclgroup.com/sustainability/jcc-scholarship) — `en`, 439 tokens, 0 env hits
11. [https://jcclgroup.com/sustainability/governance](https://jcclgroup.com/sustainability/governance) — `en`, 532 tokens, 0 env hits
12. [https://jcclgroup.com/about-us/our-history](https://jcclgroup.com/about-us/our-history) — `en`, 1,329 tokens, 1 env hits — keywords: `water`×1
13. [https://jcclgroup.com/about-us/southeast-asia-opportunity](https://jcclgroup.com/about-us/southeast-asia-opportunity) — `en`, 85 tokens, 0 env hits
14. [https://jcclgroup.com/sustainability/mindset](https://jcclgroup.com/sustainability/mindset) — `en`, 631 tokens, 0 env hits
15. [https://jcclgroup.com/sustainability/environment](https://jcclgroup.com/sustainability/environment) — `en`, 386 tokens, 20 env hits — keywords: `sustainability`×16, `sustainable`×3, `environmental`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 40
- `climate` × 10
- `environmental` × 7
- `sustainable` × 7
- `conservation` × 6
- `energy` × 5
- `emissions` × 4
- `preservation` × 1
- `environment` × 1
- `carbon` × 1
- `water` × 1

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
