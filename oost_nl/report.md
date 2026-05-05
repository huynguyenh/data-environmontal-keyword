# Word Count Report: https://www.oostnl.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** nl (primary: `nl`)
- **translated:** 0
- **total_word_count:** 7,265
- **env_word_count:** 107
- **env_orientation_raw:** 1.47%

## Multi-language alternates declared by site

- `nl` → [https://oostnl.com/](https://oostnl.com/)

## Sources cited (pages crawled)

1. [https://oostnl.com/](https://oostnl.com/) — `en`, 656 tokens, 6 env hits — keywords: `energy`×3, `sustainable`×2, `environment`×1
2. [https://oostnl.com/who-we-are](https://oostnl.com/who-we-are) — `en`, 618 tokens, 2 env hits — keywords: `environment`×2
3. [https://oostnl.com/tech](https://oostnl.com/tech) — `en`, 1,113 tokens, 11 env hits — keywords: `energy`×7, `sustainable`×3, `sustainability`×1
4. [https://oostnl.com/events/accelerate-in-the-netherlands](https://oostnl.com/events/accelerate-in-the-netherlands) — `en`, 220 tokens, 1 env hits — keywords: `environments`×1
5. [https://oostnl.com/jp](https://oostnl.com/jp) — `ja`, 161 tokens, 1 env hits — keywords: `energy`×1
6. [https://oostnl.com/events/vitafoods-europe-2026](https://oostnl.com/events/vitafoods-europe-2026) — `en`, 154 tokens, 0 env hits
7. [https://oostnl.com/energy](https://oostnl.com/energy) — `en`, 1,065 tokens, 47 env hits — keywords: `energy`×26, `sustainable`×7, `water`×6, `environmental`×3, `climate`×2, `emissions`×1, `emission`×1, `environments`×1
8. [https://oostnl.com/success-stories](https://oostnl.com/success-stories) — `en`, 6 tokens, 0 env hits
9. [https://oostnl.com/events](https://oostnl.com/events) — `en`, 145 tokens, 5 env hits — keywords: `energy`×5
10. [https://oostnl.com/how-to-set-up-a-business](https://oostnl.com/how-to-set-up-a-business) — `en`, 262 tokens, 2 env hits — keywords: `climate`×1, `energy`×1
11. [https://oostnl.com/food](https://oostnl.com/food) — `en`, 1,051 tokens, 11 env hits — keywords: `sustainable`×5, `environment`×3, `environmental`×2, `energy`×1
12. [https://oostnl.com/success-stories/fuji-oil-group](https://oostnl.com/success-stories/fuji-oil-group) — `en`, 870 tokens, 5 env hits — keywords: `environment`×2, `sustainability`×1, `sustainable`×1, `energy`×1
13. [https://oostnl.com/our-team](https://oostnl.com/our-team) — `en`, 6 tokens, 0 env hits
14. [https://oostnl.com/establish-in-east-netherlands](https://oostnl.com/establish-in-east-netherlands) — `en`, 313 tokens, 6 env hits — keywords: `energy`×4, `environment`×1, `sustainability`×1
15. [https://oostnl.com/east-netherlands](https://oostnl.com/east-netherlands) — `en`, 625 tokens, 10 env hits — keywords: `environment`×4, `sustainable`×2, `energy`×2, `climate`×2

## Env-word breakdown (matched, in original language)

- `energy` × 51
- `sustainable` × 20
- `environment` × 13
- `water` × 6
- `environmental` × 5
- `climate` × 5
- `sustainability` × 3
- `environments` × 2
- `emissions` × 1
- `emission` × 1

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
