# Word Count Report: https://www.ottodot.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,373
- **env_word_count:** 23
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://www.ottodot.com/](https://www.ottodot.com/)

## Sources cited (pages crawled)

1. [https://ottodot.com/](https://ottodot.com/) — `en`, 735 tokens, 1 env hits — keywords: `environment`×1
2. [https://ottodot.com/about-us](https://ottodot.com/about-us) — `en`, 541 tokens, 2 env hits — keywords: `energy`×2
3. [https://ottodot.com/class-and-billing-policies](https://ottodot.com/class-and-billing-policies) — `en`, 303 tokens, 0 env hits
4. [https://ottodot.com/lower-primary-science](https://ottodot.com/lower-primary-science) — `en`, 730 tokens, 6 env hits — keywords: `air`×2, `water`×2, `environment`×1, `energy`×1
5. [https://ottodot.com/00000-1](https://ottodot.com/00000-1) — `en`, 6 tokens, 0 env hits
6. [https://ottodot.com/pricing-plans](https://ottodot.com/pricing-plans) — `en`, 283 tokens, 0 env hits
7. [https://ottodot.com/testimonials](https://ottodot.com/testimonials) — `en`, 764 tokens, 0 env hits
8. [https://ottodot.com/frequently-asked-questions](https://ottodot.com/frequently-asked-questions) — `en`, 10 tokens, 0 env hits
9. [https://ottodot.com/redirecting](https://ottodot.com/redirecting) — `en`, 12 tokens, 0 env hits
10. [https://ottodot.com/teach](https://ottodot.com/teach) — `en`, 217 tokens, 0 env hits
11. [https://ottodot.com/upper-primary-science](https://ottodot.com/upper-primary-science) — `en`, 612 tokens, 10 env hits — keywords: `energy`×5, `water`×2, `air`×2, `environment`×1
12. [https://ottodot.com/post/free-primary-school-games-sg](https://ottodot.com/post/free-primary-school-games-sg) — `en`, 1,551 tokens, 0 env hits
13. [https://ottodot.com/upper-primary-math](https://ottodot.com/upper-primary-math) — `en`, 611 tokens, 0 env hits
14. [https://ottodot.com/roblox-science-games](https://ottodot.com/roblox-science-games) — `en`, 454 tokens, 0 env hits
15. [https://ottodot.com/post/roblox-parental-controls-a-singapore-parent-s-guide-to-safer-screen-time-ages-6-12](https://ottodot.com/post/roblox-parental-controls-a-singapore-parent-s-guide-to-safer-screen-time-ages-6-12) — `en`, 1,544 tokens, 4 env hits — keywords: `environment`×3, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `energy` × 8
- `environment` × 6
- `air` × 4
- `water` × 4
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
