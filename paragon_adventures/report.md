# Word Count Report: https://www.paragonadventure.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,688
- **env_word_count:** 11
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://paragonadventure.com/](https://paragonadventure.com/)

## Sources cited (pages crawled)

1. [https://paragonadventure.com/](https://paragonadventure.com/) — `en`, 264 tokens, 0 env hits
2. [https://paragonadventure.com/service](https://paragonadventure.com/service) — `en`, 156 tokens, 0 env hits
3. [https://paragonadventure.com/cdn-cgi/l/email-protection](https://paragonadventure.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
4. [https://paragonadventure.com/zip-line-programs](https://paragonadventure.com/zip-line-programs) — `en`, 407 tokens, 0 env hits
5. [https://paragonadventure.com/rock-climbing-rappelling-adventures](https://paragonadventure.com/rock-climbing-rappelling-adventures) — `en`, 586 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
6. [https://paragonadventure.com/beat-the-summer-heat-adventure](https://paragonadventure.com/beat-the-summer-heat-adventure) — `en`, 333 tokens, 1 env hits — keywords: `water`×1
7. [https://paragonadventure.com/canyoneering](https://paragonadventure.com/canyoneering) — `en`, 713 tokens, 1 env hits — keywords: `water`×1
8. [https://paragonadventure.com/adventure-day-hikes](https://paragonadventure.com/adventure-day-hikes) — `en`, 481 tokens, 1 env hits — keywords: `waterfall`×1
9. [https://paragonadventure.com/rock-climbing-adventures/private-rock-climbing-adventure](https://paragonadventure.com/rock-climbing-adventures/private-rock-climbing-adventure) — `en`, 454 tokens, 1 env hits — keywords: `water`×1
10. [https://paragonadventure.com/instructional-courses](https://paragonadventure.com/instructional-courses) — `en`, 231 tokens, 1 env hits — keywords: `environments`×1
11. [https://paragonadventure.com/special-offers](https://paragonadventure.com/special-offers) — `en`, 26 tokens, 0 env hits
12. [https://paragonadventure.com/mountain-biking-adventures/half-day-mountain-bike-adventure](https://paragonadventure.com/mountain-biking-adventures/half-day-mountain-bike-adventure) — `en`, 534 tokens, 1 env hits — keywords: `water`×1
13. [https://paragonadventure.com/canyoneering/half-day-canyoneering-intro](https://paragonadventure.com/canyoneering/half-day-canyoneering-intro) — `en`, 425 tokens, 2 env hits — keywords: `water`×2
14. [https://paragonadventure.com/large-group-adventures](https://paragonadventure.com/large-group-adventures) — `en`, 490 tokens, 0 env hits
15. [https://paragonadventure.com/mountain-biking-adventures](https://paragonadventure.com/mountain-biking-adventures) — `en`, 588 tokens, 1 env hits — keywords: `air`×1

## Env-word breakdown (matched, in original language)

- `water` × 6
- `environments` × 2
- `environment` × 1
- `waterfall` × 1
- `air` × 1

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
