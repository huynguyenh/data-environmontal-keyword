# Word Count Report: https://www.metiscapitalpartnersltd.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,180
- **env_word_count:** 47
- **env_orientation_raw:** 1.48%

## Multi-language alternates declared by site

- `en` → [https://metiscapitalpartnersltd.com/](https://metiscapitalpartnersltd.com/)

## Sources cited (pages crawled)

1. [https://metiscapitalpartnersltd.com/](https://metiscapitalpartnersltd.com/) — `en`, 101 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://metiscapitalpartnersltd.com/about](https://metiscapitalpartnersltd.com/about) — `en`, 232 tokens, 0 env hits
3. [https://metiscapitalpartnersltd.com/our-impact](https://metiscapitalpartnersltd.com/our-impact) — `en`, 507 tokens, 5 env hits — keywords: `conservation`×2, `preservation`×1, `preserve`×1, `sustainable`×1
4. [https://metiscapitalpartnersltd.com/our-work](https://metiscapitalpartnersltd.com/our-work) — `en`, 830 tokens, 19 env hits — keywords: `energy`×7, `sustainable`×6, `sustainability`×2, `eco-friendly`×1, `environmental`×1, `natural`×1, `solar`×1
5. [https://metiscapitalpartnersltd.com/venture-capital](https://metiscapitalpartnersltd.com/venture-capital) — `en`, 260 tokens, 1 env hits — keywords: `energy`×1
6. [https://metiscapitalpartnersltd.com/home-2](https://metiscapitalpartnersltd.com/home-2) — `en`, 101 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://metiscapitalpartnersltd.com/real-estate](https://metiscapitalpartnersltd.com/real-estate) — `en`, 545 tokens, 8 env hits — keywords: `environment`×3, `waterfront`×2, `sustainability`×2, `eco-friendly`×1
8. [https://metiscapitalpartnersltd.com/community-engagement](https://metiscapitalpartnersltd.com/community-engagement) — `en`, 208 tokens, 0 env hits
9. [https://metiscapitalpartnersltd.com/agriculture](https://metiscapitalpartnersltd.com/agriculture) — `en`, 176 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
10. [https://metiscapitalpartnersltd.com/energy](https://metiscapitalpartnersltd.com/energy) — `en`, 113 tokens, 9 env hits — keywords: `energy`×6, `solar`×2, `sustainable`×1
11. [https://metiscapitalpartnersltd.com/infrastructure](https://metiscapitalpartnersltd.com/infrastructure) — `en`, 107 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `sustainable` × 12
- `sustainability` × 5
- `solar` × 3
- `environment` × 3
- `conservation` × 2
- `eco-friendly` × 2
- `waterfront` × 2
- `preservation` × 1
- `preserve` × 1
- `environmental` × 1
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
