# Word Count Report: https://www.six.network

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,698
- **env_word_count:** 4
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://six.network/](https://six.network/)

## Sources cited (pages crawled)

1. [https://six.network/](https://six.network/) — `en`, 2,436 tokens, 0 env hits
2. [https://six.network/things-you-need-to-know-about-ai-for-rwa-pricing](https://six.network/things-you-need-to-know-about-ai-for-rwa-pricing) — `en`, 1,974 tokens, 0 env hits
3. [https://six.network/everything-about-nft-gen2-th](https://six.network/everything-about-nft-gen2-th) — `th`, 897 tokens, 0 env hits
4. [https://six.network/things-you-need-to-know-about-ai-for-rwa-pricing?noamp=mobile](https://six.network/things-you-need-to-know-about-ai-for-rwa-pricing?noamp=mobile) — `en`, 1,974 tokens, 0 env hits
5. [https://six.network/everything-about-nft-gen2-th?noamp=mobile](https://six.network/everything-about-nft-gen2-th?noamp=mobile) — `th`, 897 tokens, 0 env hits
6. [https://six.network/token](https://six.network/token) — `en`, 552 tokens, 0 env hits
7. [https://six.network/blog](https://six.network/blog) — `th`, 5,495 tokens, 0 env hits
8. [https://six.network/brand](https://six.network/brand) — `en`, 590 tokens, 0 env hits
9. [https://six.network/?page_id=25](https://six.network/?page_id=25) — `?`, 0 tokens, 0 env hits
10. [https://six.network/mainpage-kr](https://six.network/mainpage-kr) — `?`, 0 tokens, 0 env hits
11. [https://six.network/six-token-migration-from-stellar-to-kaia-april-2026](https://six.network/six-token-migration-from-stellar-to-kaia-april-2026) — `en`, 928 tokens, 0 env hits
12. [https://six.network/why-six-is-building-the-future-ai](https://six.network/why-six-is-building-the-future-ai) — `en`, 1,683 tokens, 2 env hits — keywords: `preserving`×1, `energy`×1
13. [https://six.network/ecosystem](https://six.network/ecosystem) — `en`, 954 tokens, 2 env hits — keywords: `environment`×2
14. [https://six.network/reinventing-the-financial-service-th](https://six.network/reinventing-the-financial-service-th) — `th`, 801 tokens, 0 env hits
15. [https://six.network/six-name-service-sns-decentralized-naming-system](https://six.network/six-name-service-sns-decentralized-naming-system) — `en`, 1,517 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `preserving` × 1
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
