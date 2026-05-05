# Word Count Report: https://www.esgtech.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,013
- **env_word_count:** 40
- **env_orientation_raw:** 0.57%

## Multi-language alternates declared by site

- `en` → [https://esgtech.co/](https://esgtech.co/)

## Sources cited (pages crawled)

1. [https://esgtech.co/](https://esgtech.co/) — `en`, 238 tokens, 0 env hits
2. [https://esgtech.co/about-us](https://esgtech.co/about-us) — `en`, 782 tokens, 20 env hits — keywords: `carbon`×8, `sustainability`×5, `sustainable`×3, `ecologists`×1, `natural`×1, `environmental`×1, `climate`×1
3. [https://esgtech.co/posts](https://esgtech.co/posts) — `en`, 459 tokens, 10 env hits — keywords: `carbon`×6, `sustainability`×2, `sustainable`×2
4. [https://esgtech.co/navigating-standards-and-frameworks-services](https://esgtech.co/navigating-standards-and-frameworks-services) — `en`, 207 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
5. [https://esgtech.co/esgdisclose](https://esgtech.co/esgdisclose) — `?`, 0 tokens, 0 env hits
6. [https://esgtech.co/third-party-assurance-auditing-services](https://esgtech.co/third-party-assurance-auditing-services) — `en`, 202 tokens, 0 env hits
7. [https://esgtech.co/Services](https://esgtech.co/Services) — `en`, 183 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://esgtech.co/schedule-demo](https://esgtech.co/schedule-demo) — `en`, 148 tokens, 0 env hits
9. [https://esgtech.co/solutions](https://esgtech.co/solutions) — `en`, 276 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1
10. [https://esgtech.co/pricing](https://esgtech.co/pricing) — `en`, 274 tokens, 0 env hits
11. [https://esgtech.co/eula](https://esgtech.co/eula) — `en`, 3,218 tokens, 0 env hits
12. [https://esgtech.co/esgadvisoryservices](https://esgtech.co/esgadvisoryservices) — `en`, 219 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1
13. [https://esgtech.co/solutions-esgmanage](https://esgtech.co/solutions-esgmanage) — `en`, 293 tokens, 1 env hits — keywords: `emissions`×1
14. [https://esgtech.co/home](https://esgtech.co/home) — `en`, 238 tokens, 0 env hits
15. [https://esgtech.co/solutions-overview](https://esgtech.co/solutions-overview) — `en`, 276 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 17
- `sustainability` × 9
- `sustainable` × 6
- `emissions` × 4
- `ecologists` × 1
- `natural` × 1
- `environmental` × 1
- `climate` × 1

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
