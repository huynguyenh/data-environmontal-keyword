# Word Count Report: https://lisavontang.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, it, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,489
- **env_word_count:** 41
- **env_orientation_raw:** 1.18%

## Multi-language alternates declared by site

- `en` → [https://lisavontang.com/](https://lisavontang.com/)
- `it` → [https://lisavontang.com/it](https://lisavontang.com/it)
- `ja` → [https://lisavontang.com/ja](https://lisavontang.com/ja)

## Sources cited (pages crawled)

1. [https://lisavontang.com/](https://lisavontang.com/) — `en`, 49 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://lisavontang.com/pages/sustainability](https://lisavontang.com/pages/sustainability) — `en`, 590 tokens, 20 env hits — keywords: `natural`×6, `sustainability`×4, `water`×2, `recycled`×2, `waste`×2, `wastage`×1, `recycling`×1, `sustainable`×1, `environmental`×1
3. [https://lisavontang.com/account](https://lisavontang.com/account) — `en`, 70 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://lisavontang.com/collections/mens-robes](https://lisavontang.com/collections/mens-robes) — `en`, 170 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://lisavontang.com/collections/men-1](https://lisavontang.com/collections/men-1) — `en`, 278 tokens, 2 env hits — keywords: `sustainability`×1, `natural`×1
6. [https://lisavontang.com/collections/womens-top](https://lisavontang.com/collections/womens-top) — `en`, 320 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://lisavontang.com/collections/mens-knitwear](https://lisavontang.com/collections/mens-knitwear) — `en`, 134 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://lisavontang.com/collections/womens-bottoms](https://lisavontang.com/collections/womens-bottoms) — `en`, 312 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://lisavontang.com/collections/women-robes](https://lisavontang.com/collections/women-robes) — `en`, 256 tokens, 2 env hits — keywords: `sustainability`×1, `natural`×1
10. [https://lisavontang.com/collections/mens-jackets](https://lisavontang.com/collections/mens-jackets) — `en`, 202 tokens, 2 env hits — keywords: `sustainability`×1, `natural`×1
11. [https://lisavontang.com/collections/women-knitwear](https://lisavontang.com/collections/women-knitwear) — `en`, 229 tokens, 2 env hits — keywords: `sustainability`×1, `natural`×1
12. [https://lisavontang.com/collections/women-outerwear-jacket](https://lisavontang.com/collections/women-outerwear-jacket) — `en`, 318 tokens, 3 env hits — keywords: `natural`×2, `sustainability`×1
13. [https://lisavontang.com/collections/women-jumpsuits](https://lisavontang.com/collections/women-jumpsuits) — `en`, 101 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://lisavontang.com/pages/biography](https://lisavontang.com/pages/biography) — `en`, 360 tokens, 2 env hits — keywords: `sustainability`×2
15. [https://lisavontang.com/collections/mens-hats](https://lisavontang.com/collections/mens-hats) — `en`, 100 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 19
- `natural` × 12
- `water` × 2
- `recycled` × 2
- `waste` × 2
- `wastage` × 1
- `recycling` × 1
- `sustainable` × 1
- `environmental` × 1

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
