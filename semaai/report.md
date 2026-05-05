# Word Count Report: https://www.semaai.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 10
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 3,326
- **env_word_count:** 5
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `id` → [https://www.semaai.com/](https://www.semaai.com/)
- `en` → [https://www.semaai.com/en](https://www.semaai.com/en)

## Sources cited (pages crawled)

1. [https://semaai.com/](https://semaai.com/) — `id`, 628 tokens, 0 env hits
2. [https://semaai.com/impact](https://semaai.com/impact) — `id`, 462 tokens, 0 env hits
3. [https://semaai.com/en/impact](https://semaai.com/en/impact) — `en`, 495 tokens, 0 env hits
4. [https://semaai.com/hubungi](https://semaai.com/hubungi) — `id`, 134 tokens, 0 env hits
5. [https://semaai.com/karir](https://semaai.com/karir) — `id`, 231 tokens, 0 env hits
6. [https://semaai.com/tentang-kami](https://semaai.com/tentang-kami) — `id`, 162 tokens, 0 env hits
7. [https://semaai.com/en](https://semaai.com/en) — `en`, 659 tokens, 3 env hits — keywords: `fertilizers`×3
8. [https://semaai.com/en/karir](https://semaai.com/en/karir) — `en`, 245 tokens, 2 env hits — keywords: `environment`×2
9. [https://semaai.com/en/tentang-kami](https://semaai.com/en/tentang-kami) — `en`, 157 tokens, 0 env hits
10. [https://semaai.com/en/hubungi](https://semaai.com/en/hubungi) — `en`, 153 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `fertilizers` × 3
- `environment` × 2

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
