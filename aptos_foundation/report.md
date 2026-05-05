# Word Count Report: https://www.aptosnetwork.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,030
- **env_word_count:** 64
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://aptosnetwork.com/](https://aptosnetwork.com/)

## Sources cited (pages crawled)

1. [https://aptosnetwork.com/](https://aptosnetwork.com/) — `en`, 1,816 tokens, 2 env hits — keywords: `energy`×2
2. [https://aptosnetwork.com/currents/aptos-foundation-flowcarbon-partner-for-sustainable-carbon-credits-and-tracking](https://aptosnetwork.com/currents/aptos-foundation-flowcarbon-partner-for-sustainable-carbon-credits-and-tracking) — `en`, 1,810 tokens, 32 env hits — keywords: `carbon`×16, `emissions`×6, `sustainable`×4, `energy`×2, `sustainability`×1, `pollution`×1, `environmental`×1, `environment`×1
3. [https://aptosnetwork.com/events/permissionless-iv](https://aptosnetwork.com/events/permissionless-iv) — `en`, 1,214 tokens, 2 env hits — keywords: `energy`×1, `recharge`×1
4. [https://aptosnetwork.com/use-cases/defi](https://aptosnetwork.com/use-cases/defi) — `en`, 1,417 tokens, 1 env hits — keywords: `energy`×1
5. [https://aptosnetwork.com/use-cases](https://aptosnetwork.com/use-cases) — `en`, 919 tokens, 0 env hits
6. [https://aptosnetwork.com/use-cases/finance](https://aptosnetwork.com/use-cases/finance) — `en`, 1,402 tokens, 1 env hits — keywords: `energy`×1
7. [https://aptosnetwork.com/use-cases/media](https://aptosnetwork.com/use-cases/media) — `en`, 1,314 tokens, 1 env hits — keywords: `energy`×1
8. [https://aptosnetwork.com/use-cases/next-gen](https://aptosnetwork.com/use-cases/next-gen) — `en`, 1,265 tokens, 1 env hits — keywords: `energy`×1
9. [https://aptosnetwork.com/whitepaper](https://aptosnetwork.com/whitepaper) — `en`, 1,178 tokens, 0 env hits
10. [https://aptosnetwork.com/currents](https://aptosnetwork.com/currents) — `en`, 1,167 tokens, 0 env hits
11. [https://aptosnetwork.com/media-kit](https://aptosnetwork.com/media-kit) — `en`, 262 tokens, 0 env hits
12. [https://aptosnetwork.com/subscribe](https://aptosnetwork.com/subscribe) — `en`, 1,237 tokens, 1 env hits — keywords: `energy`×1
13. [https://aptosnetwork.com/climate](https://aptosnetwork.com/climate) — `en`, 819 tokens, 16 env hits — keywords: `energy`×4, `emissions`×3, `waste`×3, `sustainability`×2, `natural`×2, `environmental`×1, `carbon`×1
14. [https://aptosnetwork.com/lfm](https://aptosnetwork.com/lfm) — `en`, 1,742 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
15. [https://aptosnetwork.com/foundation](https://aptosnetwork.com/foundation) — `en`, 1,468 tokens, 5 env hits — keywords: `energy`×2, `climate`×1, `sustainability`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 17
- `energy` × 16
- `emissions` × 9
- `sustainable` × 6
- `sustainability` × 5
- `waste` × 3
- `environmental` × 2
- `natural` × 2
- `pollution` × 1
- `environment` × 1
- `recharge` × 1
- `climate` × 1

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
