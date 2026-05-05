# Word Count Report: https://www.sinarmasland.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,130
- **env_word_count:** 62
- **env_orientation_raw:** 1.21%

## Multi-language alternates declared by site

- `en` → [https://sinarmasland.com/](https://sinarmasland.com/)

## Sources cited (pages crawled)

1. [https://sinarmasland.com/](https://sinarmasland.com/) — `en`, 264 tokens, 0 env hits
2. [https://sinarmasland.com/en/about-us](https://sinarmasland.com/en/about-us) — `en`, 423 tokens, 2 env hits — keywords: `environment`×1, `air`×1
3. [https://sinarmasland.com/en/sustainability](https://sinarmasland.com/en/sustainability) — `en`, 566 tokens, 47 env hits — keywords: `sustainability`×27, `sustainable`×4, `emission`×4, `environment`×3, `climate`×2, `environmental`×2, `water`×2, `energy`×2, `recycled`×1
4. [https://sinarmasland.com/id/about-bumi-serpong-damai](https://sinarmasland.com/id/about-bumi-serpong-damai) — `en`, 523 tokens, 1 env hits — keywords: `environment`×1
5. [https://sinarmasland.com/id/about-duta-pertiwi](https://sinarmasland.com/id/about-duta-pertiwi) — `en`, 517 tokens, 1 env hits — keywords: `environment`×1
6. [https://sinarmasland.com/id/about-us/awards](https://sinarmasland.com/id/about-us/awards) — `en`, 151 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://sinarmasland.com/id/about-us/board-of-directors](https://sinarmasland.com/id/about-us/board-of-directors) — `en`, 6 tokens, 0 env hits
8. [https://sinarmasland.com/id/about-us/board-of-directors-bsd](https://sinarmasland.com/id/about-us/board-of-directors-bsd) — `en`, 92 tokens, 0 env hits
9. [https://sinarmasland.com/id/about-us/board-of-directors-duti](https://sinarmasland.com/id/about-us/board-of-directors-duti) — `en`, 77 tokens, 0 env hits
10. [https://sinarmasland.com/id/about-us/history](https://sinarmasland.com/id/about-us/history) — `id`, 827 tokens, 4 env hits — keywords: `sustainable`×2, `environmental`×1, `water`×1
11. [https://sinarmasland.com/id/about-us/history-bumi-serpong-damai](https://sinarmasland.com/id/about-us/history-bumi-serpong-damai) — `id`, 455 tokens, 0 env hits
12. [https://sinarmasland.com/id/about-us/history-duta-pertiwi](https://sinarmasland.com/id/about-us/history-duta-pertiwi) — `id`, 360 tokens, 1 env hits — keywords: `water`×1
13. [https://sinarmasland.com/id/about-us/overseas-business](https://sinarmasland.com/id/about-us/overseas-business) — `en`, 420 tokens, 3 env hits — keywords: `waterloo`×2, `energy`×1
14. [https://sinarmasland.com/id/about-us](https://sinarmasland.com/id/about-us) — `en`, 423 tokens, 2 env hits — keywords: `environment`×1, `air`×1
15. [https://sinarmasland.com/id/about-us/structure-organization](https://sinarmasland.com/id/about-us/structure-organization) — `en`, 26 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 27
- `environment` × 7
- `sustainable` × 7
- `water` × 4
- `emission` × 4
- `environmental` × 3
- `energy` × 3
- `air` × 2
- `climate` × 2
- `waterloo` × 2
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
