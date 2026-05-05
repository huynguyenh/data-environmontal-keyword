# Word Count Report: https://www.protocol.ai

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 27,382
- **env_word_count:** 33
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://protocol.ai/](https://protocol.ai/)

## Sources cited (pages crawled)

1. [https://protocol.ai/](https://protocol.ai/) — `en`, 281 tokens, 0 env hits
2. [https://protocol.ai/about](https://protocol.ai/about) — `en`, 941 tokens, 1 env hits — keywords: `solaris`×1
3. [https://protocol.ai/blog](https://protocol.ai/blog) — `ca`, 579 tokens, 0 env hits
4. [https://protocol.ai/join](https://protocol.ai/join) — `en`, 323 tokens, 0 env hits
5. [https://protocol.ai/media](https://protocol.ai/media) — `en`, 244 tokens, 1 env hits — keywords: `preserve`×1
6. [https://protocol.ai/work](https://protocol.ai/work) — `en`, 359 tokens, 1 env hits — keywords: `environment`×1
7. [https://protocol.ai/404](https://protocol.ai/404) — `en`, 10 tokens, 0 env hits
8. [https://protocol.ai/rss.xml](https://protocol.ai/rss.xml) — `?`, 0 tokens, 0 env hits
9. [https://protocol.ai/blog/announcing-juan-benet-podcast-max-hodak](https://protocol.ai/blog/announcing-juan-benet-podcast-max-hodak) — `en`, 274 tokens, 0 env hits
10. [https://protocol.ai/blog/pl-genesis-hackathon](https://protocol.ai/blog/pl-genesis-hackathon) — `en`, 800 tokens, 1 env hits — keywords: `environments`×1
11. [https://protocol.ai/blog/labweek-web3-returns](https://protocol.ai/blog/labweek-web3-returns) — `en`, 641 tokens, 0 env hits
12. [https://protocol.ai/blog/the-transformative-power-of-neurotechnology](https://protocol.ai/blog/the-transformative-power-of-neurotechnology) — `en`, 5,644 tokens, 6 env hits — keywords: `climate`×2, `energy`×2, `preserving`×1, `natural`×1
13. [https://protocol.ai/blog/introducing-protocol-labs-venture-studio](https://protocol.ai/blog/introducing-protocol-labs-venture-studio) — `en`, 1,761 tokens, 1 env hits — keywords: `environment`×1
14. [https://protocol.ai/blog/bit-robot-and-the-future-of-embodied-ai](https://protocol.ai/blog/bit-robot-and-the-future-of-embodied-ai) — `en`, 8,441 tokens, 18 env hits — keywords: `environment`×11, `environments`×3, `energy`×2, `solar`×1, `emission`×1
15. [https://protocol.ai/blog/data-sovereignty-in-a-privacy-first-future](https://protocol.ai/blog/data-sovereignty-in-a-privacy-first-future) — `en`, 7,084 tokens, 4 env hits — keywords: `preserve`×1, `preservative`×1, `preserving`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `environment` × 13
- `energy` × 5
- `environments` × 4
- `preserve` × 2
- `climate` × 2
- `preserving` × 2
- `solaris` × 1
- `natural` × 1
- `solar` × 1
- `emission` × 1
- `preservative` × 1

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
