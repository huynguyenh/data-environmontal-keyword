# Word Count Report: https://www.broom.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 5,895
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `id` → [https://broom.id/](https://broom.id/)

## Sources cited (pages crawled)

1. [https://broom.id/](https://broom.id/) — `id`, 1,021 tokens, 0 env hits
2. [https://broom.id/tentang-broom](https://broom.id/tentang-broom) — `id`, 502 tokens, 0 env hits
3. [https://broom.id/syarat-dan-ketentuan](https://broom.id/syarat-dan-ketentuan) — `en`, 6 tokens, 0 env hits
4. [https://broom.id/en](https://broom.id/en) — `en`, 1,072 tokens, 0 env hits
5. [https://broom.id/broomhive](https://broom.id/broomhive) — `id`, 544 tokens, 0 env hits
6. [https://broom.id/cdn-cgi/l/email-protection](https://broom.id/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
7. [https://broom.id/blog](https://broom.id/blog) — `en`, 6 tokens, 0 env hits
8. [https://broom.id/kebijakan-privasi](https://broom.id/kebijakan-privasi) — `en`, 6 tokens, 0 env hits
9. [https://broom.id/buyback](https://broom.id/buyback) — `id`, 689 tokens, 0 env hits
10. [https://broom.id/broom-leasing-channeling](https://broom.id/broom-leasing-channeling) — `id`, 357 tokens, 0 env hits
11. [https://broom.id/en/tentang-broom](https://broom.id/en/tentang-broom) — `en`, 538 tokens, 0 env hits
12. [https://broom.id/en/syarat-dan-ketentuan](https://broom.id/en/syarat-dan-ketentuan) — `en`, 6 tokens, 0 env hits
13. [https://broom.id/en/blog](https://broom.id/en/blog) — `en`, 6 tokens, 0 env hits
14. [https://broom.id/en/buyback](https://broom.id/en/buyback) — `en`, 763 tokens, 0 env hits
15. [https://broom.id/en/broom-leasing-channeling](https://broom.id/en/broom-leasing-channeling) — `en`, 379 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
