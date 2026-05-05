# Word Count Report: https://ventures.orange.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** fr (primary: `fr`)
- **translated:** 0
- **total_word_count:** 5,140
- **env_word_count:** 9
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `fr` → [https://ventures.orange.com/](https://ventures.orange.com/)

## Sources cited (pages crawled)

1. [https://ventures.orange.com/](https://ventures.orange.com/) — `en`, 424 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1
2. [https://ventures.orange.com/about/global-champions](https://ventures.orange.com/about/global-champions) — `en`, 881 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1
3. [https://ventures.orange.com/about](https://ventures.orange.com/about) — `en`, 881 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1
4. [https://ventures.orange.com/supervizor](https://ventures.orange.com/supervizor) — `en`, 62 tokens, 0 env hits
5. [https://ventures.orange.com/africa/africa](https://ventures.orange.com/africa/africa) — `en`, 480 tokens, 0 env hits
6. [https://ventures.orange.com/toumai](https://ventures.orange.com/toumai) — `en`, 104 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://ventures.orange.com/yzr-investment](https://ventures.orange.com/yzr-investment) — `en`, 163 tokens, 0 env hits
8. [https://ventures.orange.com/africa?stage%5B%5D=MEA+Champions&stage%5B%5D=MEA+Seed](https://ventures.orange.com/africa?stage%5B%5D=MEA+Champions&stage%5B%5D=MEA+Seed) — `en`, 452 tokens, 0 env hits
9. [https://ventures.orange.com/goshaba](https://ventures.orange.com/goshaba) — `en`, 124 tokens, 0 env hits
10. [https://ventures.orange.com/portfolio?show=Founder+stories](https://ventures.orange.com/portfolio?show=Founder+stories) — `en`, 60 tokens, 0 env hits
11. [https://ventures.orange.com/africa/mea-seed-challenge](https://ventures.orange.com/africa/mea-seed-challenge) — `en`, 480 tokens, 0 env hits
12. [https://ventures.orange.com/companies/nucleon-security](https://ventures.orange.com/companies/nucleon-security) — `de`, 2 tokens, 0 env hits
13. [https://ventures.orange.com/growth](https://ventures.orange.com/growth) — `en`, 323 tokens, 0 env hits
14. [https://ventures.orange.com/portfolio](https://ventures.orange.com/portfolio) — `en`, 113 tokens, 0 env hits
15. [https://ventures.orange.com/sayna](https://ventures.orange.com/sayna) — `en`, 591 tokens, 2 env hits — keywords: `environment`×2

## Env-word breakdown (matched, in original language)

- `carbon` × 3
- `emissions` × 3
- `environment` × 2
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
