# Word Count Report: https://algorand.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,750
- **env_word_count:** 103
- **env_orientation_raw:** 0.65%

## Multi-language alternates declared by site

- `en` → [https://algorand.co/](https://algorand.co/)

## Sources cited (pages crawled)

1. [https://algorand.co/](https://algorand.co/) — `en`, 942 tokens, 4 env hits — keywords: `environmental`×3, `sustainability`×1
2. [https://algorand.co/technology/sustainability](https://algorand.co/technology/sustainability) — `en`, 1,057 tokens, 46 env hits — keywords: `energy`×13, `carbon`×8, `sustainability`×6, `sustainable`×4, `emissions`×4, `wasted`×3, `conservation`×2, `environmentally-friendly`×1, `energy-efficient`×1, `environmentally`×1, `environmental`×1, `climate`×1, `solar`×1
3. [https://algorand.co/technology/post-quantum](https://algorand.co/technology/post-quantum) — `en`, 1,631 tokens, 2 env hits — keywords: `preserved`×1, `sustainability`×1
4. [https://algorand.co/technology/research](https://algorand.co/technology/research) — `en`, 1,075 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
5. [https://algorand.co/solutions/tokenization](https://algorand.co/solutions/tokenization) — `en`, 1,191 tokens, 7 env hits — keywords: `solar`×2, `energy`×2, `environments`×1, `carbon`×1, `environmental`×1
6. [https://algorand.co/technology/the-algo](https://algorand.co/technology/the-algo) — `en`, 285 tokens, 0 env hits
7. [https://algorand.co/technology/pure-proof-of-stake](https://algorand.co/technology/pure-proof-of-stake) — `en`, 964 tokens, 12 env hits — keywords: `energy`×6, `sustainability`×3, `wasted`×2, `sustainable`×1
8. [https://algorand.co/technology/core-tech](https://algorand.co/technology/core-tech) — `en`, 1,421 tokens, 16 env hits — keywords: `energy`×6, `sustainability`×4, `environment`×3, `wasted`×2, `sustainable`×1
9. [https://algorand.co/solutions/humanitarian-payments](https://algorand.co/solutions/humanitarian-payments) — `en`, 710 tokens, 1 env hits — keywords: `environments`×1
10. [https://algorand.co/discounted-service-providers](https://algorand.co/discounted-service-providers) — `en`, 557 tokens, 0 env hits
11. [https://algorand.co/algorand-start-here](https://algorand.co/algorand-start-here) — `en`, 1,876 tokens, 0 env hits
12. [https://algorand.co/algorand-foundation/team](https://algorand.co/algorand-foundation/team) — `en`, 2,119 tokens, 6 env hits — keywords: `environmental`×2, `environments`×1, `energy`×1, `sustainable`×1, `sustainability`×1
13. [https://algorand.co/ecosystem/data-traceability](https://algorand.co/ecosystem/data-traceability) — `en`, 427 tokens, 3 env hits — keywords: `environment`×1, `sustainability`×1, `carbon`×1
14. [https://algorand.co/founding-story](https://algorand.co/founding-story) — `en`, 308 tokens, 2 env hits — keywords: `environmentally-friendly`×2
15. [https://algorand.co/algorand-foundation/board](https://algorand.co/algorand-foundation/board) — `en`, 1,187 tokens, 1 env hits — keywords: `environmental`×1

## Env-word breakdown (matched, in original language)

- `energy` × 28
- `sustainability` × 19
- `carbon` × 10
- `environmental` × 8
- `sustainable` × 8
- `wasted` × 7
- `emissions` × 4
- `environment` × 4
- `environmentally-friendly` × 3
- `solar` × 3
- `environments` × 3
- `conservation` × 2
- `energy-efficient` × 1
- `environmentally` × 1
- `climate` × 1
- `preserved` × 1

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
