# Word Count Report: https://www.scytale.digital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 9,422
- **env_word_count:** 28
- **env_orientation_raw:** 0.30%

## Sources cited (pages crawled)

1. [https://scytale.digital/](https://scytale.digital/) — `en`, 355 tokens, 2 env hits — keywords: `energy`×2
2. [https://scytale.digital/about](https://scytale.digital/about) — `en`, 258 tokens, 1 env hits — keywords: `energy`×1
3. [https://scytale.digital/blog-posts/the-platform-playbook-how-fifa-rivals-adidas-and-new-tokenomics-signal-a-re-rate-for-myth](https://scytale.digital/blog-posts/the-platform-playbook-how-fifa-rivals-adidas-and-new-tokenomics-signal-a-re-rate-for-myth) — `en`, 1,247 tokens, 4 env hits — keywords: `sustainable`×4
4. [https://scytale.digital/apply-for-funding](https://scytale.digital/apply-for-funding) — `en`, 22 tokens, 0 env hits
5. [https://scytale.digital/portfolio](https://scytale.digital/portfolio) — `en`, 29 tokens, 1 env hits — keywords: `energy`×1
6. [https://scytale.digital/blog-posts/250-million-reasons-why-this-election-matters-and-one-reason-why-its-results-wont](https://scytale.digital/blog-posts/250-million-reasons-why-this-election-matters-and-one-reason-why-its-results-wont) — `en`, 983 tokens, 0 env hits
7. [https://scytale.digital/imprint](https://scytale.digital/imprint) — `en`, 38 tokens, 0 env hits
8. [https://scytale.digital/academy](https://scytale.digital/academy) — `en`, 782 tokens, 0 env hits
9. [https://scytale.digital/community](https://scytale.digital/community) — `en`, 774 tokens, 0 env hits
10. [https://scytale.digital/sitemap](https://scytale.digital/sitemap) — `en`, 32 tokens, 0 env hits
11. [https://scytale.digital/media-kit](https://scytale.digital/media-kit) — `en`, 127 tokens, 0 env hits
12. [https://scytale.digital/blog](https://scytale.digital/blog) — `en`, 409 tokens, 0 env hits
13. [https://scytale.digital/blog-posts/acurast-research-paper](https://scytale.digital/blog-posts/acurast-research-paper) — `en`, 3,304 tokens, 8 env hits — keywords: `energy`×3, `sustainable`×2, `environment`×1, `environments`×1, `sustainability`×1
14. [https://scytale.digital/blog-posts/the-block-scytale-backs-decentralized-storage-solution-sumi-networks-3-million-raise](https://scytale.digital/blog-posts/the-block-scytale-backs-decentralized-storage-solution-sumi-networks-3-million-raise) — `en`, 295 tokens, 0 env hits
15. [https://scytale.digital/horizon-fund-1](https://scytale.digital/horizon-fund-1) — `en`, 767 tokens, 12 env hits — keywords: `energy`×12

## Env-word breakdown (matched, in original language)

- `energy` × 19
- `sustainable` × 6
- `environment` × 1
- `environments` × 1
- `sustainability` × 1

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
