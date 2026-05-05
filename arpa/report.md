# Word Count Report: https://www.arpanetwork.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en, tr (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,271
- **env_word_count:** 2
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://www.arpanetwork.io/en-US](https://www.arpanetwork.io/en-US)
- `tr` → [https://www.arpanetwork.io/tr](https://www.arpanetwork.io/tr)

## Sources cited (pages crawled)

1. [https://arpanetwork.io/en-US](https://arpanetwork.io/en-US) — `en`, 266 tokens, 0 env hits
2. [https://arpanetwork.io/en-US/about](https://arpanetwork.io/en-US/about) — `en`, 50 tokens, 0 env hits
3. [https://arpanetwork.io/tr/about](https://arpanetwork.io/tr/about) — `tr`, 82 tokens, 0 env hits
4. [https://arpanetwork.io/en-US/stake](https://arpanetwork.io/en-US/stake) — `en`, 395 tokens, 0 env hits
5. [https://arpanetwork.io/en-US/randcast](https://arpanetwork.io/en-US/randcast) — `en`, 809 tokens, 1 env hits — keywords: `emit`×1
6. [https://arpanetwork.io/en-US/tech/tss](https://arpanetwork.io/en-US/tech/tss) — `en`, 150 tokens, 0 env hits
7. [https://arpanetwork.io/en-US/tech/verifiable-ai](https://arpanetwork.io/en-US/tech/verifiable-ai) — `en`, 131 tokens, 0 env hits
8. [https://arpanetwork.io/tr](https://arpanetwork.io/tr) — `tr`, 384 tokens, 0 env hits
9. [https://arpanetwork.io/en-US/tech](https://arpanetwork.io/en-US/tech) — `?`, 0 tokens, 0 env hits
10. [https://arpanetwork.io/tr/tech](https://arpanetwork.io/tr/tech) — `?`, 0 tokens, 0 env hits
11. [https://arpanetwork.io/tr/tech/tss](https://arpanetwork.io/tr/tech/tss) — `tr`, 202 tokens, 0 env hits
12. [https://arpanetwork.io/tr/tech/verifiable-ai](https://arpanetwork.io/tr/tech/verifiable-ai) — `tr`, 280 tokens, 0 env hits
13. [https://arpanetwork.io/tr/randcast](https://arpanetwork.io/tr/randcast) — `tr`, 999 tokens, 1 env hits — keywords: `emit`×1
14. [https://arpanetwork.io/tr/stake](https://arpanetwork.io/tr/stake) — `tr`, 523 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emit` × 2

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
