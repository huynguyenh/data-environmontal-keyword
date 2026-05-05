# Word Count Report: https://www.cgv.fund

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,489
- **env_word_count:** 14
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://www.cgv.fund/](https://www.cgv.fund/)

## Sources cited (pages crawled)

1. [https://cgv.fund/](https://cgv.fund/) — `en`, 329 tokens, 0 env hits
2. [https://cgv.fund/about-1](https://cgv.fund/about-1) — `en`, 10 tokens, 0 env hits
3. [https://cgv.fund/post/the-second-japan-web3-hackathon-competition-tokyo-web3-spring-hackathon-is-about-to-begin](https://cgv.fund/post/the-second-japan-web3-hackathon-competition-tokyo-web3-spring-hackathon-is-about-to-begin) — `en`, 1,236 tokens, 4 env hits — keywords: `environment`×1, `sustainability`×1, `natural`×1, `sustainable`×1
4. [https://cgv.fund/copy-of-kirin-fund](https://cgv.fund/copy-of-kirin-fund) — `en`, 11 tokens, 0 env hits
5. [https://cgv.fund/file-share](https://cgv.fund/file-share) — `en`, 11 tokens, 0 env hits
6. [https://cgv.fund/post/cgv-research-when-news-gets-priced-and-truth-gets-financialized-how-prediction-markets-could-rev](https://cgv.fund/post/cgv-research-when-news-gets-priced-and-truth-gets-financialized-how-prediction-markets-could-rev) — `en`, 2,084 tokens, 4 env hits — keywords: `externalities`×2, `natural`×1, `sustainability`×1
7. [https://cgv.fund/copy-of-rocktreecapital](https://cgv.fund/copy-of-rocktreecapital) — `en`, 9 tokens, 0 env hits
8. [https://cgv.fund/chinese](https://cgv.fund/chinese) — `mixed`, 34 tokens, 0 env hits
9. [https://cgv.fund/blog](https://cgv.fund/blog) — `en`, 913 tokens, 0 env hits
10. [https://cgv.fund/copy-of-cryptomeria](https://cgv.fund/copy-of-cryptomeria) — `en`, 10 tokens, 0 env hits
11. [https://cgv.fund/post/cgv-26-predictions-on-the-development-of-prediction-markets-in-2026](https://cgv.fund/post/cgv-26-predictions-on-the-development-of-prediction-markets-in-2026) — `en`, 2,014 tokens, 2 env hits — keywords: `externalities`×1, `sustainability`×1
12. [https://cgv.fund/post/cgv-research-when-the-game-is-priced-and-the-outcome-is-quantified-how-prediction-markets-will-r](https://cgv.fund/post/cgv-research-when-the-game-is-priced-and-the-outcome-is-quantified-how-prediction-markets-will-r) — `en`, 1,867 tokens, 1 env hits — keywords: `ecological`×1
13. [https://cgv.fund/english](https://cgv.fund/english) — `en`, 125 tokens, 0 env hits
14. [https://cgv.fund/post/cgv-announces-investment-in-cedefi-platform-bitfi](https://cgv.fund/post/cgv-announces-investment-in-cedefi-platform-bitfi) — `en`, 432 tokens, 0 env hits
15. [https://cgv.fund/post/cgvhe-era-of-sats-is-approaching-ordinals-protocol-and-lightning-networkmay-activate-the-explosion](https://cgv.fund/post/cgvhe-era-of-sats-is-approaching-ordinals-protocol-and-lightning-networkmay-activate-the-explosion) — `en`, 2,404 tokens, 3 env hits — keywords: `ecological`×2, `natural`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `natural` × 3
- `externalities` × 3
- `ecological` × 3
- `environment` × 1
- `sustainable` × 1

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
