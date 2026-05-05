# Word Count Report: https://www.moonbeam.foundation

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,178
- **env_word_count:** 16
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://moonbeam.foundation/en-US/](https://moonbeam.foundation/en-US/)

## Sources cited (pages crawled)

1. [https://moonbeam.foundation/](https://moonbeam.foundation/) — `en`, 96 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://moonbeam.foundation/about](https://moonbeam.foundation/about) — `en`, 539 tokens, 3 env hits — keywords: `environment`×3
3. [https://moonbeam.foundation/moonriver-token-tokenomics](https://moonbeam.foundation/moonriver-token-tokenomics) — `en`, 959 tokens, 1 env hits — keywords: `emissions`×1
4. [https://moonbeam.foundation/glimmer-token-tokenomics](https://moonbeam.foundation/glimmer-token-tokenomics) — `en`, 1,295 tokens, 3 env hits — keywords: `sustainability`×2, `emissions`×1
5. [https://moonbeam.foundation/build](https://moonbeam.foundation/build) — `en`, 625 tokens, 4 env hits — keywords: `environment`×4
6. [https://moonbeam.foundation/community](https://moonbeam.foundation/community) — `en`, 649 tokens, 1 env hits — keywords: `environment`×1
7. [https://moonbeam.foundation/email-signature](https://moonbeam.foundation/email-signature) — `en`, 45 tokens, 0 env hits
8. [https://moonbeam.foundation/gaming](https://moonbeam.foundation/gaming) — `en`, 456 tokens, 1 env hits — keywords: `environment`×1
9. [https://moonbeam.foundation/moonrise](https://moonbeam.foundation/moonrise) — `en`, 525 tokens, 0 env hits
10. [https://moonbeam.foundation/networks](https://moonbeam.foundation/networks) — `en`, 151 tokens, 2 env hits — keywords: `environment`×2
11. [https://moonbeam.foundation/news](https://moonbeam.foundation/news) — `en`, 19 tokens, 0 env hits
12. [https://moonbeam.foundation/build/use-case](https://moonbeam.foundation/build/use-case) — `en`, 778 tokens, 0 env hits
13. [https://moonbeam.foundation/newsletter](https://moonbeam.foundation/newsletter) — `en`, 41 tokens, 0 env hits
14. [https://moonbeam.foundation/games](https://moonbeam.foundation/games) — `?`, 0 tokens, 0 env hits
15. [https://moonbeam.foundation/tournaments](https://moonbeam.foundation/tournaments) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 11
- `sustainability` × 3
- `emissions` × 2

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
