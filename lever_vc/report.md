# Word Count Report: https://www.levervc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,839
- **env_word_count:** 29
- **env_orientation_raw:** 0.42%

## Multi-language alternates declared by site

- `en` → [https://levervc.com/](https://levervc.com/)

## Sources cited (pages crawled)

1. [https://levervc.com/](https://levervc.com/) — `en`, 398 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
2. [https://levervc.com/mission-barns](https://levervc.com/mission-barns) — `en`, 117 tokens, 0 env hits
3. [https://levervc.com/team](https://levervc.com/team) — `en`, 2,351 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://levervc.com/portfolio](https://levervc.com/portfolio) — `en`, 1,291 tokens, 0 env hits
5. [https://levervc.com/opportunity](https://levervc.com/opportunity) — `en`, 729 tokens, 21 env hits — keywords: `environmental`×6, `sustainable`×6, `sustainability`×3, `emissions`×2, `natural`×1, `environment`×1, `climate`×1, `waste`×1
6. [https://levervc.com/different-approch](https://levervc.com/different-approch) — `en`, 678 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
7. [https://levervc.com/insights](https://levervc.com/insights) — `en`, 330 tokens, 2 env hits — keywords: `emissions`×1, `sustainability`×1
8. [https://levervc.com/the-better-meat-co](https://levervc.com/the-better-meat-co) — `en`, 132 tokens, 0 env hits
9. [https://levervc.com/turtletree-labs](https://levervc.com/turtletree-labs) — `en`, 129 tokens, 0 env hits
10. [https://levervc.com/the-good-spoon](https://levervc.com/the-good-spoon) — `en`, 120 tokens, 0 env hits
11. [https://levervc.com/marvelous-foods](https://levervc.com/marvelous-foods) — `en`, 112 tokens, 0 env hits
12. [https://levervc.com/grounded](https://levervc.com/grounded) — `en`, 114 tokens, 0 env hits
13. [https://levervc.com/mozza](https://levervc.com/mozza) — `en`, 115 tokens, 0 env hits
14. [https://levervc.com/blackbird-foods](https://levervc.com/blackbird-foods) — `en`, 109 tokens, 0 env hits
15. [https://levervc.com/bluu-biosciences](https://levervc.com/bluu-biosciences) — `en`, 114 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `sustainability` × 7
- `environmental` × 6
- `emissions` × 3
- `natural` × 1
- `environment` × 1
- `climate` × 1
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
