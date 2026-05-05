# Word Count Report: https://www.beenext.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,040
- **env_word_count:** 45
- **env_orientation_raw:** 0.45%

## Multi-language alternates declared by site

- `en` → [https://beenext.com/](https://beenext.com/)

## Sources cited (pages crawled)

1. [https://beenext.com/](https://beenext.com/) — `en`, 684 tokens, 4 env hits — keywords: `environment`×1, `environmental`×1, `climate`×1, `sustainability`×1
2. [https://beenext.com/blog](https://beenext.com/blog) — `en`, 1,501 tokens, 14 env hits — keywords: `climate`×10, `sustainable`×2, `environment`×2
3. [https://beenext.com/on-a-mission-to-deliver-tomorrows-education-today](https://beenext.com/on-a-mission-to-deliver-tomorrows-education-today) — `en`, 741 tokens, 0 env hits
4. [https://beenext.com/jp](https://beenext.com/jp) — `ja`, 278 tokens, 0 env hits
5. [https://beenext.com/fleetx](https://beenext.com/fleetx) — `en`, 330 tokens, 0 env hits
6. [https://beenext.com/portfolio](https://beenext.com/portfolio) — `en`, 325 tokens, 0 env hits
7. [https://beenext.com/a-lesson-on-resilience](https://beenext.com/a-lesson-on-resilience) — `en`, 398 tokens, 0 env hits
8. [https://beenext.com/beliefs](https://beenext.com/beliefs) — `en`, 1,763 tokens, 3 env hits — keywords: `energy`×1, `natural`×1, `climate`×1
9. [https://beenext.com/nobroker](https://beenext.com/nobroker) — `en`, 412 tokens, 0 env hits
10. [https://beenext.com/our-founders-enduring-journey-in-the-fight-against-covid-19](https://beenext.com/our-founders-enduring-journey-in-the-fight-against-covid-19) — `en`, 477 tokens, 0 env hits
11. [https://beenext.com/trusting-social](https://beenext.com/trusting-social) — `en`, 367 tokens, 0 env hits
12. [https://beenext.com/public-information](https://beenext.com/public-information) — `mixed`, 33 tokens, 0 env hits
13. [https://beenext.com/phi-commerce-redefining-payments-in-india-through-innovative-omnichannel-payment-solution](https://beenext.com/phi-commerce-redefining-payments-in-india-through-innovative-omnichannel-payment-solution) — `en`, 984 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://beenext.com/combating-climate-change-through-innovative-solutions](https://beenext.com/combating-climate-change-through-innovative-solutions) — `en`, 609 tokens, 23 env hits — keywords: `climate`×23
15. [https://beenext.com/digitising-the-worlds-second-largest-gold-market](https://beenext.com/digitising-the-worlds-second-largest-gold-market) — `en`, 1,138 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 35
- `environment` × 3
- `sustainable` × 3
- `environmental` × 1
- `sustainability` × 1
- `energy` × 1
- `natural` × 1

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
