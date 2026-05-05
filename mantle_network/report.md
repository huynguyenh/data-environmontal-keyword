# Word Count Report: https://www.mantle.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja, ru, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,286
- **env_word_count:** 10
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://www.mantle.xyz/](https://www.mantle.xyz/)
- `ja` → [https://www.mantle.xyz/ja/](https://www.mantle.xyz/ja/)
- `ru` → [https://www.mantle.xyz/ru/](https://www.mantle.xyz/ru/)
- `zh` → [https://www.mantle.xyz/zh/](https://www.mantle.xyz/zh/)

## Sources cited (pages crawled)

1. [https://mantle.xyz/](https://mantle.xyz/) — `en`, 421 tokens, 0 env hits
2. [https://mantle.xyz/mnt](https://mantle.xyz/mnt) — `en`, 252 tokens, 0 env hits
3. [https://mantle.xyz/ecofund](https://mantle.xyz/ecofund) — `en`, 892 tokens, 0 env hits
4. [https://mantle.xyz/dapp](https://mantle.xyz/dapp) — `en`, 13,746 tokens, 8 env hits — keywords: `sustainable`×4, `emitted`×2, `conserve`×2
5. [https://mantle.xyz/buildonmantle](https://mantle.xyz/buildonmantle) — `en`, 9 tokens, 0 env hits
6. [https://mantle.xyz/contentcreatorterms](https://mantle.xyz/contentcreatorterms) — `en`, 3,776 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
7. [https://mantle.xyz/dapp-listing](https://mantle.xyz/dapp-listing) — `en`, 9 tokens, 0 env hits
8. [https://mantle.xyz/developers](https://mantle.xyz/developers) — `en`, 186 tokens, 0 env hits
9. [https://mantle.xyz/events](https://mantle.xyz/events) — `en`, 261 tokens, 0 env hits
10. [https://mantle.xyz/fiatonramp](https://mantle.xyz/fiatonramp) — `en`, 53 tokens, 0 env hits
11. [https://mantle.xyz/grants](https://mantle.xyz/grants) — `en`, 399 tokens, 0 env hits
12. [https://mantle.xyz/grants/_components/BuildthonProgram](https://mantle.xyz/grants/_components/BuildthonProgram) — `en`, 73 tokens, 0 env hits
13. [https://mantle.xyz/grants/_components/Desc](https://mantle.xyz/grants/_components/Desc) — `en`, 47 tokens, 0 env hits
14. [https://mantle.xyz/grants/_components/Events](https://mantle.xyz/grants/_components/Events) — `en`, 28 tokens, 0 env hits
15. [https://mantle.xyz/grants/_components/ScaleWithUs](https://mantle.xyz/grants/_components/ScaleWithUs) — `en`, 134 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `emitted` × 2
- `conserve` × 2
- `natural` × 1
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
