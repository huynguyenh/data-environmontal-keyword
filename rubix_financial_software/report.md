# Word Count Report: https://www.rubix.net

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,877
- **env_word_count:** 91
- **env_orientation_raw:** 1.16%

## Multi-language alternates declared by site

- `en` → [https://rubix.net/](https://rubix.net/)

## Sources cited (pages crawled)

1. [https://rubix.net/](https://rubix.net/) — `en`, 709 tokens, 1 env hits — keywords: `preserving`×1
2. [https://rubix.net/about](https://rubix.net/about) — `en`, 305 tokens, 0 env hits
3. [https://rubix.net/the-sustainable-blockchain-solution-a-green-initiative](https://rubix.net/the-sustainable-blockchain-solution-a-green-initiative) — `en`, 1,404 tokens, 48 env hits — keywords: `sustainable`×10, `carbon`×9, `sustainability`×6, `emissions`×4, `energy`×4, `environmental`×4, `eco-friendly`×3, `environmentally`×2, `climate`×2, `energy-efficient`×2, `environmentally-conscious`×1, `wastage`×1
4. [https://rubix.net/driving-sustainable-innovations](https://rubix.net/driving-sustainable-innovations) — `en`, 209 tokens, 16 env hits — keywords: `sustainable`×7, `environmental`×3, `eco-friendly`×2, `carbon`×1, `waste`×1, `conserving`×1, `natural`×1
5. [https://rubix.net/rwa-tokenization](https://rubix.net/rwa-tokenization) — `en`, 470 tokens, 2 env hits — keywords: `sustainable`×2
6. [https://rubix.net/martech](https://rubix.net/martech) — `en`, 654 tokens, 5 env hits — keywords: `sustainability`×2, `environmental`×1, `energy`×1, `sustainable`×1
7. [https://rubix.net/blog](https://rubix.net/blog) — `en`, 249 tokens, 4 env hits — keywords: `sustainable`×4
8. [https://rubix.net/fintech](https://rubix.net/fintech) — `en`, 636 tokens, 2 env hits — keywords: `preserving`×1, `sustainable`×1
9. [https://rubix.net/tokenized-finance-stack](https://rubix.net/tokenized-finance-stack) — `en`, 531 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://rubix.net/rubix-ai-assurance](https://rubix.net/rubix-ai-assurance) — `en`, 365 tokens, 1 env hits — keywords: `wasted`×1
11. [https://rubix.net/trie](https://rubix.net/trie) — `en`, 391 tokens, 1 env hits — keywords: `preserved`×1
12. [https://rubix.net/build](https://rubix.net/build) — `en`, 570 tokens, 5 env hits — keywords: `climate`×3, `environment`×1, `carbon`×1
13. [https://rubix.net/wellness-cafe](https://rubix.net/wellness-cafe) — `en`, 422 tokens, 2 env hits — keywords: `sustainable`×2
14. [https://rubix.net/adtech](https://rubix.net/adtech) — `en`, 576 tokens, 2 env hits — keywords: `waste`×1, `sustainable`×1
15. [https://rubix.net/identity-and-security](https://rubix.net/identity-and-security) — `en`, 386 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 30
- `carbon` × 11
- `sustainability` × 8
- `environmental` × 8
- `energy` × 5
- `eco-friendly` × 5
- `climate` × 5
- `emissions` × 4
- `preserving` × 2
- `environmentally` × 2
- `energy-efficient` × 2
- `waste` × 2
- `environmentally-conscious` × 1
- `wastage` × 1
- `conserving` × 1
- `natural` × 1
- `wasted` × 1
- `preserved` × 1
- `environment` × 1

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
