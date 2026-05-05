# Word Count Report: https://www.pitango.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,998
- **env_word_count:** 57
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://pitango.com/](https://pitango.com/)

## Sources cited (pages crawled)

1. [https://pitango.com/](https://pitango.com/) — `en`, 310 tokens, 1 env hits — keywords: `waste`×1
2. [https://pitango.com/about](https://pitango.com/about) — `en`, 711 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://pitango.com/resources](https://pitango.com/resources) — `en`, 2,002 tokens, 6 env hits — keywords: `sustainability`×3, `energy`×2, `waste`×1
4. [https://pitango.com/sustainability/sustainability-hub](https://pitango.com/sustainability/sustainability-hub) — `en`, 360 tokens, 13 env hits — keywords: `sustainability`×11, `climate`×1, `environment`×1
5. [https://pitango.com/sustainability](https://pitango.com/sustainability) — `en`, 800 tokens, 28 env hits — keywords: `sustainability`×17, `sustainable`×3, `environment`×3, `carbon`×2, `environmental`×2, `climate`×1
6. [https://pitango.com/portfolio](https://pitango.com/portfolio) — `en`, 191 tokens, 0 env hits
7. [https://pitango.com/resources/pitango-march-2026-newsletter](https://pitango.com/resources/pitango-march-2026-newsletter) — `en`, 460 tokens, 0 env hits
8. [https://pitango.com/resources/founder-story-anat-shakedd-nexite](https://pitango.com/resources/founder-story-anat-shakedd-nexite) — `en`, 3,444 tokens, 0 env hits
9. [https://pitango.com/team](https://pitango.com/team) — `en`, 215 tokens, 0 env hits
10. [https://pitango.com/resources/founder-story-orr-inbar-quanthealth](https://pitango.com/resources/founder-story-orr-inbar-quanthealth) — `en`, 2,012 tokens, 0 env hits
11. [https://pitango.com/resources/founder-story-oded-melamed-ceo-at-quantum-source](https://pitango.com/resources/founder-story-oded-melamed-ceo-at-quantum-source) — `en`, 2,324 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
12. [https://pitango.com/resources/founder-story-oren-kaniel-appsflyer](https://pitango.com/resources/founder-story-oren-kaniel-appsflyer) — `en`, 1,457 tokens, 3 env hits — keywords: `sustainable`×1, `environments`×1, `environment`×1
13. [https://pitango.com/healthtech](https://pitango.com/healthtech) — `en`, 595 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://pitango.com/first](https://pitango.com/first) — `en`, 568 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://pitango.com/growth](https://pitango.com/growth) — `en`, 549 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 35
- `environment` × 6
- `sustainable` × 4
- `waste` × 2
- `energy` × 2
- `climate` × 2
- `carbon` × 2
- `environmental` × 2
- `natural` × 1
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
