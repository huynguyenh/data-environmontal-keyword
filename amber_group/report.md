# Word Count Report: https://www.ambergroup.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,351
- **env_word_count:** 50
- **env_orientation_raw:** 0.93%

## Multi-language alternates declared by site

- `en` → [https://ambergroup.io/](https://ambergroup.io/)

## Sources cited (pages crawled)

1. [https://ambergroup.io/](https://ambergroup.io/) — `en`, 928 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://ambergroup.io/sustainability](https://ambergroup.io/sustainability) — `en`, 389 tokens, 32 env hits — keywords: `carbon`×16, `emissions`×4, `climate`×4, `sustainability`×3, `energy`×2, `sustainable`×1, `emission`×1, `conservation`×1
3. [https://ambergroup.io/products/dwm](https://ambergroup.io/products/dwm) — `en`, 1,021 tokens, 3 env hits — keywords: `sustainability`×1, `sustainable`×1, `environment`×1
4. [https://ambergroup.io/cdn-cgi/l/email-protection](https://ambergroup.io/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
5. [https://ambergroup.io/news](https://ambergroup.io/news) — `en`, 210 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://ambergroup.io/security](https://ambergroup.io/security) — `en`, 702 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
7. [https://ambergroup.io/products/assetmanagement](https://ambergroup.io/products/assetmanagement) — `en`, 448 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
8. [https://ambergroup.io/products/alir](https://ambergroup.io/products/alir) — `en`, 512 tokens, 2 env hits — keywords: `sustainability`×1, `environments`×1
9. [https://ambergroup.io/products/infrastructure](https://ambergroup.io/products/infrastructure) — `en`, 193 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://ambergroup.io/team](https://ambergroup.io/team) — `en`, 251 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://ambergroup.io/clients](https://ambergroup.io/clients) — `en`, 317 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
12. [https://ambergroup.io/awards](https://ambergroup.io/awards) — `en`, 220 tokens, 2 env hits — keywords: `sustainability`×2
13. [https://ambergroup.io/licensing](https://ambergroup.io/licensing) — `en`, 160 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 16
- `sustainability` × 15
- `sustainable` × 5
- `emissions` × 4
- `climate` × 4
- `energy` × 2
- `emission` × 1
- `conservation` × 1
- `environment` × 1
- `environments` × 1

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
