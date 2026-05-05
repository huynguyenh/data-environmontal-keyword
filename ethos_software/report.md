# Word Count Report: https://www.ethossoftware.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,694
- **env_word_count:** 6
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://ethossoftware.com/](https://ethossoftware.com/)

## Sources cited (pages crawled)

1. [https://ethossoftware.com/](https://ethossoftware.com/) — `en`, 166 tokens, 0 env hits
2. [https://ethossoftware.com/about](https://ethossoftware.com/about) — `en`, 417 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://ethossoftware.com/sell-a-business](https://ethossoftware.com/sell-a-business) — `en`, 276 tokens, 0 env hits
4. [https://ethossoftware.com/portfolio](https://ethossoftware.com/portfolio) — `en`, 692 tokens, 1 env hits — keywords: `environments`×1
5. [https://ethossoftware.com/blog](https://ethossoftware.com/blog) — `en`, 1,222 tokens, 1 env hits — keywords: `environments`×1
6. [https://ethossoftware.com/home](https://ethossoftware.com/home) — `en`, 166 tokens, 0 env hits
7. [https://ethossoftware.com/blog?offset=1484248260025](https://ethossoftware.com/blog?offset=1484248260025) — `en`, 153 tokens, 0 env hits
8. [https://ethossoftware.com/blog?offset=1481135460507&reversePaginate=true](https://ethossoftware.com/blog?offset=1481135460507&reversePaginate=true) — `en`, 1,222 tokens, 1 env hits — keywords: `environments`×1
9. [https://ethossoftware.com/blog/ethos-acquires-drevidence](https://ethossoftware.com/blog/ethos-acquires-drevidence) — `en`, 162 tokens, 0 env hits
10. [https://ethossoftware.com/blog?author=536e9027e4b089c2cb913639](https://ethossoftware.com/blog?author=536e9027e4b089c2cb913639) — `en`, 208 tokens, 0 env hits
11. [https://ethossoftware.com/blog/ethos-petersons-acquires-animal-behavior-college](https://ethossoftware.com/blog/ethos-petersons-acquires-animal-behavior-college) — `en`, 292 tokens, 0 env hits
12. [https://ethossoftware.com/blog/ethos-acquires-mailgate](https://ethossoftware.com/blog/ethos-acquires-mailgate) — `en`, 193 tokens, 1 env hits — keywords: `natural`×1
13. [https://ethossoftware.com/blog/tdv-is-now-ethos-software](https://ethossoftware.com/blog/tdv-is-now-ethos-software) — `en`, 169 tokens, 0 env hits
14. [https://ethossoftware.com/blog/tdv-acquires-growflow](https://ethossoftware.com/blog/tdv-acquires-growflow) — `en`, 189 tokens, 0 env hits
15. [https://ethossoftware.com/blog?author=55d4bc56e4b0a5150b38519b](https://ethossoftware.com/blog?author=55d4bc56e4b0a5150b38519b) — `en`, 1,167 tokens, 1 env hits — keywords: `environments`×1

## Env-word breakdown (matched, in original language)

- `environments` × 4
- `sustainable` × 1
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
