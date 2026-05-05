# Word Count Report: https://www.689cloud.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,615
- **env_word_count:** 30
- **env_orientation_raw:** 0.53%

## Multi-language alternates declared by site

- `en` → [https://dev-website.689cloud.com/](https://dev-website.689cloud.com/)
- `ja` → [https://dev-website.689cloud.com/ja/](https://dev-website.689cloud.com/ja/)

## Sources cited (pages crawled)

1. [https://dev-website.689cloud.com/](https://dev-website.689cloud.com/) — `en`, 294 tokens, 1 env hits — keywords: `environment`×1
2. [https://dev-website.689cloud.com/about-689cloud](https://dev-website.689cloud.com/about-689cloud) — `en`, 125 tokens, 0 env hits
3. [https://dev-website.689cloud.com/support-securedrive/operating-environments](https://dev-website.689cloud.com/support-securedrive/operating-environments) — `en`, 173 tokens, 4 env hits — keywords: `environments`×3, `environment`×1
4. [https://dev-website.689cloud.com/ja/about-689cloud](https://dev-website.689cloud.com/ja/about-689cloud) — `ja`, 9 tokens, 0 env hits
5. [https://dev-website.689cloud.com/ja/support-securedrive/operating-environments](https://dev-website.689cloud.com/ja/support-securedrive/operating-environments) — `en`, 174 tokens, 4 env hits — keywords: `environments`×3, `environment`×1
6. [https://dev-website.689cloud.com/blogs/how-to-send-documents-securely-via-email](https://dev-website.689cloud.com/blogs/how-to-send-documents-securely-via-email) — `en`, 1,072 tokens, 2 env hits — keywords: `environments`×1, `watermarks`×1
7. [https://dev-website.689cloud.com/ja](https://dev-website.689cloud.com/ja) — `ja`, 32 tokens, 0 env hits
8. [https://dev-website.689cloud.com/pricing](https://dev-website.689cloud.com/pricing) — `en`, 511 tokens, 9 env hits — keywords: `watermark`×9
9. [https://dev-website.689cloud.com/securedrive](https://dev-website.689cloud.com/securedrive) — `en`, 521 tokens, 3 env hits — keywords: `watermarks`×2, `environment`×1
10. [https://dev-website.689cloud.com/blogs](https://dev-website.689cloud.com/blogs) — `en`, 630 tokens, 1 env hits — keywords: `environment`×1
11. [https://dev-website.689cloud.com/support-securemail](https://dev-website.689cloud.com/support-securemail) — `en`, 62 tokens, 0 env hits
12. [https://dev-website.689cloud.com/offshore-software-development](https://dev-website.689cloud.com/offshore-software-development) — `en`, 614 tokens, 0 env hits
13. [https://dev-website.689cloud.com/blogs/5-common-mistakes-when-sending-sensitive-data-by-email](https://dev-website.689cloud.com/blogs/5-common-mistakes-when-sending-sensitive-data-by-email) — `en`, 998 tokens, 3 env hits — keywords: `environment`×1, `watermark`×1, `watermarks`×1
14. [https://dev-website.689cloud.com/securemail](https://dev-website.689cloud.com/securemail) — `en`, 340 tokens, 3 env hits — keywords: `watermarks`×3
15. [https://dev-website.689cloud.com/support-download](https://dev-website.689cloud.com/support-download) — `en`, 60 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `watermark` × 10
- `environments` × 7
- `watermarks` × 7
- `environment` × 6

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
