# Word Count Report: https://www.substack.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,307
- **env_word_count:** 8
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://substack.com/](https://substack.com/)

## Sources cited (pages crawled)

1. [https://substack.com/](https://substack.com/) — `en`, 42 tokens, 0 env hits
2. [https://substack.com/explore](https://substack.com/explore) — `en`, 31 tokens, 0 env hits
3. [https://substack.com/features](https://substack.com/features) — `en`, 3,688 tokens, 0 env hits
4. [https://substack.com/about?utm_source=substack&utm_medium=web&utm_content=footer](https://substack.com/about?utm_source=substack&utm_medium=web&utm_content=footer) — `en`, 1,305 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://substack.com/leaderboard/technology/paid](https://substack.com/leaderboard/technology/paid) — `en`, 15 tokens, 0 env hits
6. [https://substack.com/leaderboard/technology/rising](https://substack.com/leaderboard/technology/rising) — `en`, 15 tokens, 0 env hits
7. [https://substack.com/top/technology](https://substack.com/top/technology) — `en`, 3,019 tokens, 3 env hits — keywords: `energy`×1, `climate`×1, `environment`×1
8. [https://substack.com/growthfeatures?utm_source=menu-dropdown](https://substack.com/growthfeatures?utm_source=menu-dropdown) — `en`, 599 tokens, 0 env hits
9. [https://substack.com/leaderboard/technology/paid?utm_source=substack&utm_medium=web&utm_content=footer](https://substack.com/leaderboard/technology/paid?utm_source=substack&utm_medium=web&utm_content=footer) — `en`, 15 tokens, 0 env hits
10. [https://substack.com/features?utm_source=substack&utm_medium=web&utm_content=footer](https://substack.com/features?utm_source=substack&utm_medium=web&utm_content=footer) — `en`, 3,688 tokens, 0 env hits
11. [https://substack.com/leaderboard/culture/paid](https://substack.com/leaderboard/culture/paid) — `en`, 15 tokens, 0 env hits
12. [https://substack.com/leaderboard/culture/rising](https://substack.com/leaderboard/culture/rising) — `en`, 15 tokens, 0 env hits
13. [https://substack.com/top/culture](https://substack.com/top/culture) — `en`, 2,830 tokens, 4 env hits — keywords: `water`×2, `climate`×1, `environment`×1
14. [https://substack.com/leaderboard/business/paid](https://substack.com/leaderboard/business/paid) — `en`, 15 tokens, 0 env hits
15. [https://substack.com/leaderboard/business/rising](https://substack.com/leaderboard/business/rising) — `en`, 15 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 2
- `environment` × 2
- `water` × 2
- `sustainable` × 1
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
