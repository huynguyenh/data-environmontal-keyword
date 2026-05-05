# Word Count Report: https://www.sime.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,415
- **env_word_count:** 81
- **env_orientation_raw:** 1.83%

## Multi-language alternates declared by site

- `en` → [https://sime.com/](https://sime.com/)

## Sources cited (pages crawled)

1. [https://sime.com/](https://sime.com/) — `en`, 260 tokens, 0 env hits
2. [https://sime.com/about/our-history](https://sime.com/about/our-history) — `en`, 345 tokens, 0 env hits
3. [https://sime.com/about/bridging-opportunities](https://sime.com/about/bridging-opportunities) — `en`, 177 tokens, 0 env hits
4. [https://sime.com/about/futures-made-better](https://sime.com/about/futures-made-better) — `en`, 367 tokens, 0 env hits
5. [https://sime.com/sustainability/planet](https://sime.com/sustainability/planet) — `en`, 189 tokens, 13 env hits — keywords: `sustainability`×2, `environmental`×2, `climate`×2, `emissions`×2, `ecological`×1, `sustainable`×1, `energy`×1, `waste`×1, `carbon`×1
6. [https://sime.com/about/board-of-directors](https://sime.com/about/board-of-directors) — `en`, 507 tokens, 0 env hits
7. [https://sime.com/sustainability/people](https://sime.com/sustainability/people) — `en`, 85 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://sime.com/sustainability/profit](https://sime.com/sustainability/profit) — `en`, 25 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
9. [https://sime.com/about/executive-leadership](https://sime.com/about/executive-leadership) — `en`, 173 tokens, 0 env hits
10. [https://sime.com/about/awards](https://sime.com/about/awards) — `en`, 37 tokens, 0 env hits
11. [https://sime.com/about/who-we-are](https://sime.com/about/who-we-are) — `en`, 244 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
12. [https://sime.com/sustainability/governance](https://sime.com/sustainability/governance) — `en`, 738 tokens, 8 env hits — keywords: `sustainability`×7, `environment`×1
13. [https://sime.com/sustainability/blueprint](https://sime.com/sustainability/blueprint) — `en`, 469 tokens, 32 env hits — keywords: `sustainability`×11, `sustainable`×7, `emissions`×5, `carbon`×3, `climate`×2, `environmental`×1, `energy`×1, `waste`×1, `water`×1
14. [https://sime.com/about/futures-made-better/chairmans-foreword](https://sime.com/about/futures-made-better/chairmans-foreword) — `en`, 574 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://sime.com/sustainability/sustainable-partnerships](https://sime.com/sustainability/sustainable-partnerships) — `en`, 225 tokens, 22 env hits — keywords: `sustainable`×8, `environmental`×2, `solar`×2, `energy`×2, `sustainability`×1, `environment`×1, `water`×1, `conservation`×1, `waste`×1, `carbon`×1, `emissions`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 25
- `sustainable` × 18
- `emissions` × 8
- `environmental` × 5
- `climate` × 5
- `carbon` × 5
- `energy` × 4
- `waste` × 3
- `environment` × 2
- `water` × 2
- `solar` × 2
- `ecological` × 1
- `conservation` × 1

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
