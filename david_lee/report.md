# Word Count Report: https://www.daslee.me

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,169
- **env_word_count:** 5
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://daslee.me/](https://daslee.me/)

## Sources cited (pages crawled)

1. [https://daslee.me/](https://daslee.me/) — `en`, 668 tokens, 1 env hits — keywords: `environment`×1
2. [https://daslee.me/have-you-thought-about-gaming-twitter](https://daslee.me/have-you-thought-about-gaming-twitter) — `en`, 635 tokens, 3 env hits — keywords: `pollute`×2, `watershed`×1
3. [https://daslee.me/have-you-thought-about-gaming-twitter?share=facebook](https://daslee.me/have-you-thought-about-gaming-twitter?share=facebook) — `?`, 0 tokens, 0 env hits
4. [https://daslee.me/have-you-thought-about-gaming-twitter?share=x](https://daslee.me/have-you-thought-about-gaming-twitter?share=x) — `unknown`, 0 tokens, 0 env hits
5. [https://daslee.me/page/8](https://daslee.me/page/8) — `en`, 544 tokens, 0 env hits
6. [https://daslee.me/valuation-vs-ownership](https://daslee.me/valuation-vs-ownership) — `en`, 397 tokens, 0 env hits
7. [https://daslee.me/2014/12](https://daslee.me/2014/12) — `en`, 87 tokens, 0 env hits
8. [https://daslee.me/2018/05](https://daslee.me/2018/05) — `en`, 132 tokens, 0 env hits
9. [https://daslee.me/ten-things-i-think-i-think-2014](https://daslee.me/ten-things-i-think-i-think-2014) — `en`, 1,401 tokens, 0 env hits
10. [https://daslee.me/page/2](https://daslee.me/page/2) — `en`, 589 tokens, 0 env hits
11. [https://daslee.me/2013/12](https://daslee.me/2013/12) — `en`, 132 tokens, 0 env hits
12. [https://daslee.me/2012/05](https://daslee.me/2012/05) — `en`, 483 tokens, 0 env hits
13. [https://daslee.me/2013/11](https://daslee.me/2013/11) — `en`, 189 tokens, 0 env hits
14. [https://daslee.me/soulcycle-how-i-built-this-notes](https://daslee.me/soulcycle-how-i-built-this-notes) — `en`, 839 tokens, 1 env hits — keywords: `water`×1
15. [https://daslee.me/2014/04](https://daslee.me/2014/04) — `en`, 73 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `pollute` × 2
- `environment` × 1
- `watershed` × 1
- `water` × 1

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
