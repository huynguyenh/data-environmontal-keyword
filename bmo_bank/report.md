# Word Count Report: https://commercial.bmo.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, fr (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,837
- **env_word_count:** 33
- **env_orientation_raw:** 0.86%

## Multi-language alternates declared by site

- `en` → [https://commercial.bmo.com/en/](https://commercial.bmo.com/en/)
- `fr` → [https://commercial.bmo.com/fr/](https://commercial.bmo.com/fr/)

## Sources cited (pages crawled)

1. [https://commercial.bmo.com/en/us](https://commercial.bmo.com/en/us) — `en`, 257 tokens, 0 env hits
2. [https://commercial.bmo.com/en/us/about-us/leadership](https://commercial.bmo.com/en/us/about-us/leadership) — `en`, 56 tokens, 0 env hits
3. [https://commercial.bmo.com/en/us/podcasts/sustainability-leaders](https://commercial.bmo.com/en/us/podcasts/sustainability-leaders) — `en`, 266 tokens, 14 env hits — keywords: `sustainability`×7, `climate`×4, `sustainable`×3
4. [https://commercial.bmo.com/en/us/about-us](https://commercial.bmo.com/en/us/about-us) — `en`, 390 tokens, 3 env hits — keywords: `environmental`×2, `sustainable`×1
5. [https://commercial.bmo.com/en/us/questions-about-tariffs](https://commercial.bmo.com/en/us/questions-about-tariffs) — `en`, 437 tokens, 0 env hits
6. [https://commercial.bmo.com/en/ca/about-us](https://commercial.bmo.com/en/ca/about-us) — `en`, 391 tokens, 3 env hits — keywords: `environmental`×2, `sustainable`×1
7. [https://commercial.bmo.com/en/ca/about-us/leadership](https://commercial.bmo.com/en/ca/about-us/leadership) — `en`, 80 tokens, 0 env hits
8. [https://commercial.bmo.com/en/ca/sustainable-real-estate](https://commercial.bmo.com/en/ca/sustainable-real-estate) — `en`, 525 tokens, 7 env hits — keywords: `sustainable`×3, `carbon`×2, `sustainability`×1, `environmental`×1
9. [https://commercial.bmo.com/en/ca/questions-about-tariffs](https://commercial.bmo.com/en/ca/questions-about-tariffs) — `en`, 437 tokens, 0 env hits
10. [https://commercial.bmo.com/en/us/solutions/sustainable-finance](https://commercial.bmo.com/en/us/solutions/sustainable-finance) — `en`, 28 tokens, 0 env hits
11. [https://commercial.bmo.com/en/us/solutions](https://commercial.bmo.com/en/us/solutions) — `en`, 104 tokens, 0 env hits
12. [https://commercial.bmo.com/en/us/find-a-banker](https://commercial.bmo.com/en/us/find-a-banker) — `en`, 120 tokens, 0 env hits
13. [https://commercial.bmo.com/en/us/cross-border-perspectives](https://commercial.bmo.com/en/us/cross-border-perspectives) — `en`, 361 tokens, 1 env hits — keywords: `environment`×1
14. [https://commercial.bmo.com/en/us/podcasts](https://commercial.bmo.com/en/us/podcasts) — `en`, 253 tokens, 5 env hits — keywords: `sustainability`×2, `climate`×2, `sustainable`×1
15. [https://commercial.bmo.com/en/us/industry-expertise](https://commercial.bmo.com/en/us/industry-expertise) — `en`, 132 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 10
- `sustainable` × 9
- `climate` × 6
- `environmental` × 5
- `carbon` × 2
- `environment` × 1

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
