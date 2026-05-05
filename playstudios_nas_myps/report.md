# Word Count Report: https://www.playstudios.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,111
- **env_word_count:** 9
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://playstudios.com/](https://playstudios.com/)

## Sources cited (pages crawled)

1. [https://playstudios.com/](https://playstudios.com/) — `en`, 383 tokens, 0 env hits
2. [https://playstudios.com/about-us](https://playstudios.com/about-us) — `en`, 3,417 tokens, 3 env hits — keywords: `air`×2, `waterfront`×1
3. [https://playstudios.com/tetris](https://playstudios.com/tetris) — `en`, 298 tokens, 0 env hits
4. [https://playstudios.com/myvegas-bingo](https://playstudios.com/myvegas-bingo) — `en`, 370 tokens, 0 env hits
5. [https://playstudios.com/spider-solitaire](https://playstudios.com/spider-solitaire) — `en`, 370 tokens, 0 env hits
6. [https://playstudios.com/brainium](https://playstudios.com/brainium) — `en`, 591 tokens, 1 env hits — keywords: `air`×1
7. [https://playstudios.com/press](https://playstudios.com/press) — `en`, 9,184 tokens, 3 env hits — keywords: `environment`×1, `recycled`×1, `water`×1
8. [https://playstudios.com/tetris-block-party](https://playstudios.com/tetris-block-party) — `en`, 424 tokens, 0 env hits
9. [https://playstudios.com/mgm-slots-live](https://playstudios.com/mgm-slots-live) — `en`, 381 tokens, 0 env hits
10. [https://playstudios.com/games](https://playstudios.com/games) — `en`, 292 tokens, 0 env hits
11. [https://playstudios.com/myvegas-blackjack](https://playstudios.com/myvegas-blackjack) — `en`, 449 tokens, 0 env hits
12. [https://playstudios.com/mykonami-slots](https://playstudios.com/mykonami-slots) — `en`, 521 tokens, 0 env hits
13. [https://playstudios.com/tetris-block-puzzle](https://playstudios.com/tetris-block-puzzle) — `en`, 335 tokens, 0 env hits
14. [https://playstudios.com/pop-slots](https://playstudios.com/pop-slots) — `en`, 426 tokens, 0 env hits
15. [https://playstudios.com/las-vegas](https://playstudios.com/las-vegas) — `en`, 670 tokens, 2 env hits — keywords: `energy`×1, `air`×1

## Env-word breakdown (matched, in original language)

- `air` × 4
- `waterfront` × 1
- `environment` × 1
- `recycled` × 1
- `water` × 1
- `energy` × 1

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
