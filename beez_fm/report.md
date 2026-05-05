# Word Count Report: https://www.beez-fm.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,224
- **env_word_count:** 93
- **env_orientation_raw:** 2.20%

## Multi-language alternates declared by site

- `en` → [https://beez-fm.com/](https://beez-fm.com/)

## Sources cited (pages crawled)

1. [https://beez-fm.com/](https://beez-fm.com/) — `en`, 477 tokens, 4 env hits — keywords: `energy`×2, `carbon`×1, `environment`×1
2. [https://beez-fm.com/for-obm-partners.html](https://beez-fm.com/for-obm-partners.html) — `en`, 590 tokens, 8 env hits — keywords: `energy`×6, `solar`×2
3. [https://beez-fm.com/index.html](https://beez-fm.com/index.html) — `en`, 477 tokens, 4 env hits — keywords: `energy`×2, `carbon`×1, `environment`×1
4. [https://beez-fm.com/for-greentech.html](https://beez-fm.com/for-greentech.html) — `en`, 852 tokens, 19 env hits — keywords: `energy`×13, `environmental`×2, `solar`×2, `carbon`×1, `water`×1
5. [https://beez-fm.com/for-green-capital.html](https://beez-fm.com/for-green-capital.html) — `en`, 628 tokens, 23 env hits — keywords: `energy`×9, `carbon`×7, `climate`×2, `emissions`×2, `sustainability`×1, `solar`×1, `water`×1
6. [https://beez-fm.com/for-buildings.html](https://beez-fm.com/for-buildings.html) — `en`, 384 tokens, 10 env hits — keywords: `energy`×6, `carbon`×4
7. [https://beez-fm.com/for-enterprise-fm.html](https://beez-fm.com/for-enterprise-fm.html) — `en`, 816 tokens, 25 env hits — keywords: `energy`×14, `carbon`×3, `air`×2, `climate`×2, `water`×1, `environmental`×1, `waste`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `energy` × 52
- `carbon` × 17
- `solar` × 5
- `climate` × 4
- `environmental` × 3
- `water` × 3
- `environment` × 2
- `emissions` × 2
- `sustainability` × 2
- `air` × 2
- `waste` × 1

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
