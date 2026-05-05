# Word Count Report: https://near.foundation

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 43,509
- **env_word_count:** 137
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://near.foundation/](https://near.foundation/)

## Sources cited (pages crawled)

1. [https://near.foundation/](https://near.foundation/) — `en`, 352 tokens, 1 env hits — keywords: `carbon`×1
2. [https://near.foundation/about](https://near.foundation/about) — `en`, 603 tokens, 0 env hits
3. [https://near.foundation/fork-that-official-rules](https://near.foundation/fork-that-official-rules) — `en`, 659 tokens, 0 env hits
4. [https://near.foundation/cdn-cgi/l/email-protection](https://near.foundation/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
5. [https://near.foundation/blog/introducing-the-near-foundation](https://near.foundation/blog/introducing-the-near-foundation) — `en`, 3,212 tokens, 1 env hits — keywords: `environment`×1
6. [https://near.foundation/?tag=partnerships](https://near.foundation/?tag=partnerships) — `en`, 4,563 tokens, 6 env hits — keywords: `sustainability`×3, `environment`×1, `sustainable`×1, `climate`×1
7. [https://near.foundation/?tag=web3-gaming](https://near.foundation/?tag=web3-gaming) — `en`, 3,379 tokens, 6 env hits — keywords: `environment`×3, `sustainability`×3
8. [https://near.foundation/blog/how-the-near-foundation-is-supporting-network-decentralization](https://near.foundation/blog/how-the-near-foundation-is-supporting-network-decentralization) — `en`, 1,923 tokens, 0 env hits
9. [https://near.foundation/blog/the-near-blockchain-is-climate-neutral](https://near.foundation/blog/the-near-blockchain-is-climate-neutral) — `en`, 1,394 tokens, 40 env hits — keywords: `carbon`×14, `energy`×11, `climate`×10, `emissions`×3, `wasted`×1, `environment`×1
10. [https://near.foundation/blog/near-climate-neutral-product](https://near.foundation/blog/near-climate-neutral-product) — `en`, 1,344 tokens, 60 env hits — keywords: `carbon`×21, `emissions`×15, `climate`×13, `energy`×3, `emitting`×2, `emission`×2, `preserve`×1, `environment`×1, `air`×1, `waste`×1
11. [https://near.foundation/blog/what-the-near-foundation-does](https://near.foundation/blog/what-the-near-foundation-does) — `en`, 2,917 tokens, 3 env hits — keywords: `sustainable`×3
12. [https://near.foundation/blog/near-launches-1-million-marketing-competition-and-virtual-conference](https://near.foundation/blog/near-launches-1-million-marketing-competition-and-virtual-conference) — `en`, 486 tokens, 0 env hits
13. [https://near.foundation/blog/near-announces-800-million-in-funding-initiatives-to-support-ecosystem-growth](https://near.foundation/blog/near-announces-800-million-in-funding-initiatives-to-support-ecosystem-growth) — `en`, 704 tokens, 0 env hits
14. [https://near.foundation/?tag=ecosystem](https://near.foundation/?tag=ecosystem) — `en`, 10,430 tokens, 10 env hits — keywords: `sustainable`×4, `carbon`×2, `water`×2, `environment`×1, `sustainability`×1
15. [https://near.foundation/?tag=community](https://near.foundation/?tag=community) — `en`, 11,543 tokens, 10 env hits — keywords: `sustainable`×4, `carbon`×2, `water`×2, `environment`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 40
- `climate` × 24
- `emissions` × 18
- `energy` × 14
- `sustainable` × 12
- `environment` × 9
- `sustainability` × 8
- `water` × 4
- `emitting` × 2
- `emission` × 2
- `wasted` × 1
- `preserve` × 1
- `air` × 1
- `waste` × 1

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
