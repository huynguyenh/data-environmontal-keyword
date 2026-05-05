# Word Count Report: https://www.astonmartin.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,423
- **env_word_count:** 35
- **env_orientation_raw:** 2.46%

## Multi-language alternates declared by site

- `en` → [https://www.astonmartin.com/en-us/welcome](https://www.astonmartin.com/en-us/welcome)

## Sources cited (pages crawled)

1. [https://astonmartin.com/en/welcome](https://astonmartin.com/en/welcome) — `en`, 56 tokens, 0 env hits
2. [https://astonmartin.com/en](https://astonmartin.com/en) — `en`, 225 tokens, 0 env hits
3. [https://astonmartin.com/en/corporate/about-us/governance](https://astonmartin.com/en/corporate/about-us/governance) — `en`, 33 tokens, 0 env hits
4. [https://astonmartin.com/en/corporate/about-us/strategy](https://astonmartin.com/en/corporate/about-us/strategy) — `en`, 176 tokens, 0 env hits
5. [https://astonmartin.com/en/corporate/about-us/locations](https://astonmartin.com/en/corporate/about-us/locations) — `en`, 106 tokens, 0 env hits
6. [https://astonmartin.com/en/corporate/sustainability](https://astonmartin.com/en/corporate/sustainability) — `en`, 131 tokens, 10 env hits — keywords: `sustainability`×5, `climate`×2, `environment`×2, `sustainable`×1
7. [https://astonmartin.com/en/corporate/sustainability/tackling-climate-change](https://astonmartin.com/en/corporate/sustainability/tackling-climate-change) — `en`, 71 tokens, 5 env hits — keywords: `climate`×4, `sustainability`×1
8. [https://astonmartin.com/en/corporate/sustainability/better-environment](https://astonmartin.com/en/corporate/sustainability/better-environment) — `en`, 72 tokens, 5 env hits — keywords: `environment`×3, `sustainability`×1, `climate`×1
9. [https://astonmartin.com/en/corporate/sustainability/investing-in-people](https://astonmartin.com/en/corporate/sustainability/investing-in-people) — `en`, 71 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://astonmartin.com/en/corporate/sustainability/responsible-business](https://astonmartin.com/en/corporate/sustainability/responsible-business) — `en`, 85 tokens, 3 env hits — keywords: `sustainability`×3
11. [https://astonmartin.com/en/corporate/sustainability/sustainability-reports](https://astonmartin.com/en/corporate/sustainability/sustainability-reports) — `en`, 117 tokens, 10 env hits — keywords: `sustainability`×10
12. [https://astonmartin.com/en/corporate/about-us](https://astonmartin.com/en/corporate/about-us) — `en`, 259 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://astonmartin.com/en/corporate/sustainability/anti-slavery-policy](https://astonmartin.com/en/corporate/sustainability/anti-slavery-policy) — `?`, 0 tokens, 0 env hits
14. [https://astonmartin.com/en/corporate/about-us/governance/board](https://astonmartin.com/en/corporate/about-us/governance/board) — `en`, 16 tokens, 0 env hits
15. [https://astonmartin.com/en/corporate/about-us/governance/leadership](https://astonmartin.com/en/corporate/about-us/governance/leadership) — `en`, 5 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 22
- `climate` × 7
- `environment` × 5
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
