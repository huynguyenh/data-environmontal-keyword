# Word Count Report: https://www.kfcventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,571
- **env_word_count:** 13
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://kfcventures.com/](https://kfcventures.com/)

## Sources cited (pages crawled)

1. [https://kfcventures.com/](https://kfcventures.com/) — `en`, 216 tokens, 0 env hits
2. [https://kfcventures.com/about-company](https://kfcventures.com/about-company) — `en`, 123 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://kfcventures.com/genie-platforms](https://kfcventures.com/genie-platforms) — `en`, 224 tokens, 0 env hits
4. [https://kfcventures.com/our-approach](https://kfcventures.com/our-approach) — `en`, 366 tokens, 1 env hits — keywords: `environmental`×1
5. [https://kfcventures.com/security](https://kfcventures.com/security) — `en`, 132 tokens, 0 env hits
6. [https://kfcventures.com/green-my-carbon](https://kfcventures.com/green-my-carbon) — `en`, 247 tokens, 8 env hits — keywords: `carbon`×5, `climate`×1, `emission`×1, `sustainable`×1
7. [https://kfcventures.com/1-finity-consulting](https://kfcventures.com/1-finity-consulting) — `en`, 196 tokens, 0 env hits
8. [https://kfcventures.com/ai-ml](https://kfcventures.com/ai-ml) — `en`, 156 tokens, 0 env hits
9. [https://kfcventures.com/editmate](https://kfcventures.com/editmate) — `en`, 212 tokens, 0 env hits
10. [https://kfcventures.com/trivi-consulting](https://kfcventures.com/trivi-consulting) — `en`, 198 tokens, 2 env hits — keywords: `sustainable`×2
11. [https://kfcventures.com/cardup](https://kfcventures.com/cardup) — `en`, 223 tokens, 0 env hits
12. [https://kfcventures.com/bfsi](https://kfcventures.com/bfsi) — `en`, 159 tokens, 0 env hits
13. [https://kfcventures.com/hrtech](https://kfcventures.com/hrtech) — `en`, 231 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://kfcventures.com/spread](https://kfcventures.com/spread) — `en`, 220 tokens, 0 env hits
15. [https://kfcventures.com/our-leadership](https://kfcventures.com/our-leadership) — `en`, 668 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `carbon` × 5
- `environmental` × 1
- `climate` × 1
- `emission` × 1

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
