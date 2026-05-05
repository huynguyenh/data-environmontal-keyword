# Word Count Report: https://www.loophealth.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 30,461
- **env_word_count:** 8
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://loophealth.id/](https://loophealth.id/)

## Sources cited (pages crawled)

1. [https://loophealth.id/](https://loophealth.id/) — `id`, 397 tokens, 0 env hits
2. [https://loophealth.id/kebijakan-editorial](https://loophealth.id/kebijakan-editorial) — `id`, 264 tokens, 0 env hits
3. [https://loophealth.id/loop-membership](https://loophealth.id/loop-membership) — `id`, 982 tokens, 0 env hits
4. [https://loophealth.id/syarat-dan-ketentuan](https://loophealth.id/syarat-dan-ketentuan) — `id`, 2,988 tokens, 0 env hits
5. [https://loophealth.id/blog](https://loophealth.id/blog) — `id`, 1,061 tokens, 0 env hits
6. [https://loophealth.id/tentang-loop](https://loophealth.id/tentang-loop) — `id`, 506 tokens, 0 env hits
7. [https://loophealth.id/konsultasi-form](https://loophealth.id/konsultasi-form) — `id`, 167 tokens, 0 env hits
8. [https://loophealth.id/cerita-member](https://loophealth.id/cerita-member) — `id`, 507 tokens, 0 env hits
9. [https://loophealth.id/loop-personal](https://loophealth.id/loop-personal) — `id`, 494 tokens, 0 env hits
10. [https://loophealth.id/loop-partners](https://loophealth.id/loop-partners) — `id`, 552 tokens, 0 env hits
11. [https://loophealth.id/kebijakan-privasi](https://loophealth.id/kebijakan-privasi) — `id`, 2,056 tokens, 0 env hits
12. [https://loophealth.id/diabetes-calculator](https://loophealth.id/diabetes-calculator) — `id`, 136 tokens, 0 env hits
13. [https://loophealth.id/partnership-form](https://loophealth.id/partnership-form) — `id`, 165 tokens, 0 env hits
14. [https://loophealth.id/post/7-hal-yang-perlu-diperhatikan-penderita-diabetes](https://loophealth.id/post/7-hal-yang-perlu-diperhatikan-penderita-diabetes) — `id`, 10,097 tokens, 4 env hits — keywords: `air`×4
15. [https://loophealth.id/post/apa-itu-terapi-insulin](https://loophealth.id/post/apa-itu-terapi-insulin) — `id`, 10,089 tokens, 4 env hits — keywords: `air`×4

## Env-word breakdown (matched, in original language)

- `air` × 8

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
