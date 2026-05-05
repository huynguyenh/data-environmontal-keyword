# Word Count Report: https://www.afterwork.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 25,625
- **env_word_count:** 38
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://afterwork.vc/](https://afterwork.vc/)

## Sources cited (pages crawled)

1. [https://afterwork.vc/](https://afterwork.vc/) — `en`, 945 tokens, 0 env hits
2. [https://afterwork.vc/who-we-are](https://afterwork.vc/who-we-are) — `en`, 996 tokens, 0 env hits
3. [https://afterwork.vc/for-investors](https://afterwork.vc/for-investors) — `en`, 711 tokens, 0 env hits
4. [https://afterwork.vc/our-process](https://afterwork.vc/our-process) — `en`, 1,068 tokens, 0 env hits
5. [https://afterwork.vc/for-founders](https://afterwork.vc/for-founders) — `en`, 1,003 tokens, 0 env hits
6. [https://afterwork.vc/blog](https://afterwork.vc/blog) — `en`, 2,501 tokens, 2 env hits — keywords: `carbon`×1, `energy`×1
7. [https://afterwork.vc/portfolio](https://afterwork.vc/portfolio) — `en`, 2,353 tokens, 7 env hits — keywords: `energy`×5, `climate`×1, `water`×1
8. [https://afterwork.vc/fab](https://afterwork.vc/fab) — `en`, 661 tokens, 0 env hits
9. [https://afterwork.vc/articles/spotlight-on-anna-podolsky-founder-of-lyka](https://afterwork.vc/articles/spotlight-on-anna-podolsky-founder-of-lyka) — `en`, 2,469 tokens, 4 env hits — keywords: `natural`×3, `energy`×1
10. [https://afterwork.vc/articles/investment-principles](https://afterwork.vc/articles/investment-principles) — `en`, 2,311 tokens, 2 env hits — keywords: `sustainable`×1, `energy`×1
11. [https://afterwork.vc/articles/investment-notes-samphire](https://afterwork.vc/articles/investment-notes-samphire) — `en`, 2,343 tokens, 2 env hits — keywords: `environments`×1, `energy`×1
12. [https://afterwork.vc/articles/investment-notes-lyka](https://afterwork.vc/articles/investment-notes-lyka) — `en`, 2,042 tokens, 6 env hits — keywords: `carbon`×2, `natural`×1, `environment`×1, `sustainability`×1, `sustainable`×1
13. [https://afterwork.vc/articles/the-future-of-direct-to-consumer](https://afterwork.vc/articles/the-future-of-direct-to-consumer) — `en`, 2,970 tokens, 15 env hits — keywords: `eroded`×3, `carbon`×2, `sustainable`×1, `preserving`×1, `natural`×1, `sustainability`×1, `eco-friendly`×1, `environmentally-conscious`×1, `emissions`×1, `recycled`×1, `water`×1, `environments`×1
14. [https://afterwork.vc/articles/investment-notes-prophero](https://afterwork.vc/articles/investment-notes-prophero) — `en`, 1,919 tokens, 0 env hits
15. [https://afterwork.vc/articles/first-close](https://afterwork.vc/articles/first-close) — `en`, 1,333 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 9
- `carbon` × 5
- `natural` × 5
- `sustainable` × 3
- `eroded` × 3
- `water` × 2
- `environments` × 2
- `sustainability` × 2
- `climate` × 1
- `environment` × 1
- `preserving` × 1
- `eco-friendly` × 1
- `environmentally-conscious` × 1
- `emissions` × 1
- `recycled` × 1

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
