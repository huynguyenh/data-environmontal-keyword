# Word Count Report: https://www.kaironlabs.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,512
- **env_word_count:** 7
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://kaironlabs.com/](https://kaironlabs.com/)

## Sources cited (pages crawled)

1. [https://kaironlabs.com/](https://kaironlabs.com/) — `en`, 14 tokens, 0 env hits
2. [https://kaironlabs.com/about](https://kaironlabs.com/about) — `en`, 11 tokens, 0 env hits
3. [https://kaironlabs.com/services](https://kaironlabs.com/services) — `en`, 17 tokens, 0 env hits
4. [https://kaironlabs.com/blog](https://kaironlabs.com/blog) — `en`, 258 tokens, 0 env hits
5. [https://kaironlabs.com/404](https://kaironlabs.com/404) — `?`, 0 tokens, 0 env hits
6. [https://kaironlabs.com/kyc-and-aml-policy](https://kaironlabs.com/kyc-and-aml-policy) — `en`, 1,473 tokens, 3 env hits — keywords: `environment`×3
7. [https://kaironlabs.com/faq](https://kaironlabs.com/faq) — `en`, 789 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://kaironlabs.com/blog/our-view-on-crypto-market-making](https://kaironlabs.com/blog/our-view-on-crypto-market-making) — `en`, 1,158 tokens, 0 env hits
9. [https://kaironlabs.com/blog/weekly-crypto-market-update-september-11-2023](https://kaironlabs.com/blog/weekly-crypto-market-update-september-11-2023) — `en`, 847 tokens, 1 env hits — keywords: `energy`×1
10. [https://kaironlabs.com/blog/karate-combat-x-kairon-labs](https://kaironlabs.com/blog/karate-combat-x-kairon-labs) — `en`, 693 tokens, 2 env hits — keywords: `environments`×2
11. [https://kaironlabs.com/blog/weekly-crypto-market-update-october-17-2023](https://kaironlabs.com/blog/weekly-crypto-market-update-october-17-2023) — `en`, 704 tokens, 0 env hits
12. [https://kaironlabs.com/blog/weekly-crypto-market-update-july-31-2023](https://kaironlabs.com/blog/weekly-crypto-market-update-july-31-2023) — `en`, 884 tokens, 0 env hits
13. [https://kaironlabs.com/blog/crypto-market-update-dec-26-2022](https://kaironlabs.com/blog/crypto-market-update-dec-26-2022) — `en`, 804 tokens, 0 env hits
14. [https://kaironlabs.com/blog/accountability-over-anonymity-redbelly-s-purpose-built-rwa-tokenization](https://kaironlabs.com/blog/accountability-over-anonymity-redbelly-s-purpose-built-rwa-tokenization) — `en`, 895 tokens, 0 env hits
15. [https://kaironlabs.com/blog/weekly-crypto-market-update-march-20-2023](https://kaironlabs.com/blog/weekly-crypto-market-update-march-20-2023) — `en`, 965 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `environments` × 2
- `sustainable` × 1
- `energy` × 1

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
