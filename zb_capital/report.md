# Word Count Report: https://zb-capital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,277
- **env_word_count:** 11
- **env_orientation_raw:** 0.48%

## Multi-language alternates declared by site

- `en` → [https://www.zb-capital.com/](https://www.zb-capital.com/)

## Sources cited (pages crawled)

1. [https://zb-capital.com/](https://zb-capital.com/) — `en`, 187 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://zb-capital.com/about](https://zb-capital.com/about) — `en`, 256 tokens, 3 env hits — keywords: `sustainable`×2, `preserve`×1
3. [https://zb-capital.com/z-dealstack](https://zb-capital.com/z-dealstack) — `en`, 330 tokens, 5 env hits — keywords: `preservation`×2, `sustainable`×1, `preserve`×1, `preserving`×1
4. [https://zb-capital.com/team](https://zb-capital.com/team) — `en`, 367 tokens, 1 env hits — keywords: `energy`×1
5. [https://zb-capital.com/copy-of-team](https://zb-capital.com/copy-of-team) — `en`, 35 tokens, 0 env hits
6. [https://zb-capital.com/post/active-noise-cancellation-anc-technology-developed-by-silentium](https://zb-capital.com/post/active-noise-cancellation-anc-technology-developed-by-silentium) — `en`, 145 tokens, 0 env hits
7. [https://zb-capital.com/post/how-does-silentium-s-active-noice-cancelling-technology-work](https://zb-capital.com/post/how-does-silentium-s-active-noice-cancelling-technology-work) — `en`, 37 tokens, 0 env hits
8. [https://zb-capital.com/post/move-it-has-partnered-with-tribe-to-offer-connected-fitness-solutions](https://zb-capital.com/post/move-it-has-partnered-with-tribe-to-offer-connected-fitness-solutions) — `en`, 91 tokens, 0 env hits
9. [https://zb-capital.com/post/copy-of-10-strategies-that-will-work-for-your-company-in-2018](https://zb-capital.com/post/copy-of-10-strategies-that-will-work-for-your-company-in-2018) — `en`, 124 tokens, 0 env hits
10. [https://zb-capital.com/post/3-choice-technology-from-china](https://zb-capital.com/post/3-choice-technology-from-china) — `en`, 114 tokens, 0 env hits
11. [https://zb-capital.com/blog](https://zb-capital.com/blog) — `en`, 223 tokens, 0 env hits
12. [https://zb-capital.com/post/malaysia-ranks-among-the-top-5-emerging-markets](https://zb-capital.com/post/malaysia-ranks-among-the-top-5-emerging-markets) — `en`, 48 tokens, 0 env hits
13. [https://zb-capital.com/post/countdown-to-2023](https://zb-capital.com/post/countdown-to-2023) — `en`, 51 tokens, 0 env hits
14. [https://zb-capital.com/post/personal-sound-bubble-by-silentium](https://zb-capital.com/post/personal-sound-bubble-by-silentium) — `en`, 74 tokens, 1 env hits — keywords: `environment`×1
15. [https://zb-capital.com/post/phbs-cjbs-global-pitch-competition](https://zb-capital.com/post/phbs-cjbs-global-pitch-competition) — `en`, 195 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `preserve` × 2
- `preservation` × 2
- `preserving` × 1
- `energy` × 1
- `environment` × 1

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
