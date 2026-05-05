# Word Count Report: https://www.bettercapital.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,625
- **env_word_count:** 23
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://bettercapital.vc/](https://bettercapital.vc/)

## Sources cited (pages crawled)

1. [https://bettercapital.vc/](https://bettercapital.vc/) — `en`, 173 tokens, 0 env hits
2. [https://bettercapital.vc/stories](https://bettercapital.vc/stories) — `en`, 172 tokens, 0 env hits
3. [https://bettercapital.vc/notes](https://bettercapital.vc/notes) — `en`, 278 tokens, 0 env hits
4. [https://bettercapital.vc/notes/how-deeply-passionate-do-you-feel-about-the-problem](https://bettercapital.vc/notes/how-deeply-passionate-do-you-feel-about-the-problem) — `en`, 155 tokens, 0 env hits
5. [https://bettercapital.vc/founders](https://bettercapital.vc/founders) — `en`, 2,612 tokens, 0 env hits
6. [https://bettercapital.vc/portfolio](https://bettercapital.vc/portfolio) — `en`, 2,294 tokens, 20 env hits — keywords: `climate`×4, `solar`×3, `carbon`×2, `water`×2, `air`×2, `purification`×2, `sustainability`×1, `energy`×1, `sustainable`×1, `waste`×1, `eco-friendly`×1
7. [https://bettercapital.vc/community](https://bettercapital.vc/community) — `en`, 241 tokens, 1 env hits — keywords: `energy`×1
8. [https://bettercapital.vc/service-providers](https://bettercapital.vc/service-providers) — `en`, 173 tokens, 0 env hits
9. [https://bettercapital.vc/notes/long-term-company](https://bettercapital.vc/notes/long-term-company) — `en`, 187 tokens, 0 env hits
10. [https://bettercapital.vc/credits](https://bettercapital.vc/credits) — `en`, 23 tokens, 0 env hits
11. [https://bettercapital.vc/media](https://bettercapital.vc/media) — `en`, 419 tokens, 2 env hits — keywords: `climate`×2
12. [https://bettercapital.vc/cal](https://bettercapital.vc/cal) — `en`, 40 tokens, 0 env hits
13. [https://bettercapital.vc/indiglo](https://bettercapital.vc/indiglo) — `en`, 689 tokens, 0 env hits
14. [https://bettercapital.vc/shopside](https://bettercapital.vc/shopside) — `en`, 173 tokens, 0 env hits
15. [https://bettercapital.vc/oaas](https://bettercapital.vc/oaas) — `en`, 996 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 6
- `solar` × 3
- `carbon` × 2
- `energy` × 2
- `water` × 2
- `air` × 2
- `purification` × 2
- `sustainability` × 1
- `sustainable` × 1
- `waste` × 1
- `eco-friendly` × 1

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
