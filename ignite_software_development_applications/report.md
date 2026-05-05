# Word Count Report: https://www.ignite.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,885
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://ignite.com/](https://ignite.com/)

## Sources cited (pages crawled)

1. [https://ignite.com/](https://ignite.com/) — `en`, 558 tokens, 1 env hits — keywords: `environment`×1
2. [https://ignite.com/about](https://ignite.com/about) — `en`, 384 tokens, 0 env hits
3. [https://ignite.com/blog](https://ignite.com/blog) — `en`, 937 tokens, 0 env hits
4. [https://ignite.com/marketplace](https://ignite.com/marketplace) — `en`, 379 tokens, 0 env hits
5. [https://ignite.com/blog/ignite-cli-v29-a-milestone-for-cosmos-app-development](https://ignite.com/blog/ignite-cli-v29-a-milestone-for-cosmos-app-development) — `en`, 675 tokens, 0 env hits
6. [https://ignite.com/blog/introducing-efficient-testnet-workflows](https://ignite.com/blog/introducing-efficient-testnet-workflows) — `en`, 477 tokens, 1 env hits — keywords: `environment`×1
7. [https://ignite.com/blog/announcing-app-challenge-empowering-chain-innovation-bounty](https://ignite.com/blog/announcing-app-challenge-empowering-chain-innovation-bounty) — `en`, 429 tokens, 0 env hits
8. [https://ignite.com/blog/introducing-spaceship-advanced-chain-deployment](https://ignite.com/blog/introducing-spaceship-advanced-chain-deployment) — `en`, 800 tokens, 3 env hits — keywords: `environments`×1, `environment`×1, `preserving`×1
9. [https://ignite.com/blog/helping-developers-build-the-future-of-the-Interchain-Ecosystem](https://ignite.com/blog/helping-developers-build-the-future-of-the-Interchain-Ecosystem) — `en`, 1,070 tokens, 1 env hits — keywords: `environment`×1
10. [https://ignite.com/blog/coffee-together-at-awesomwasm-hackathon](https://ignite.com/blog/coffee-together-at-awesomwasm-hackathon) — `en`, 623 tokens, 0 env hits
11. [https://ignite.com/blog/ignite-new-version-and-dev-updates](https://ignite.com/blog/ignite-new-version-and-dev-updates) — `en`, 809 tokens, 0 env hits
12. [https://ignite.com/blog/introducing-the-ignite-marketplace-for-cosmos-builders](https://ignite.com/blog/introducing-the-ignite-marketplace-for-cosmos-builders) — `en`, 954 tokens, 0 env hits
13. [https://ignite.com/blog/ignite-latest-news-and-developments](https://ignite.com/blog/ignite-latest-news-and-developments) — `en`, 542 tokens, 0 env hits
14. [https://ignite.com/blog/ignite-latest-release-v0-26-1](https://ignite.com/blog/ignite-latest-release-v0-26-1) — `en`, 563 tokens, 0 env hits
15. [https://ignite.com/blog/two-new-products-announced-at-cosmoverse-2022](https://ignite.com/blog/two-new-products-announced-at-cosmoverse-2022) — `en`, 685 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `environments` × 1
- `preserving` × 1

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
