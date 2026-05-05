# Word Count Report: https://www.silencelaboratories.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,984
- **env_word_count:** 17
- **env_orientation_raw:** 0.28%

## Multi-language alternates declared by site

- `en` → [https://silencelaboratories.com/](https://silencelaboratories.com/)

## Sources cited (pages crawled)

1. [https://silencelaboratories.com/](https://silencelaboratories.com/) — `en`, 578 tokens, 4 env hits — keywords: `preserving`×4
2. [https://silencelaboratories.com/about](https://silencelaboratories.com/about) — `en`, 309 tokens, 0 env hits
3. [https://silencelaboratories.com/customer-stories](https://silencelaboratories.com/customer-stories) — `en`, 147 tokens, 0 env hits
4. [https://silencelaboratories.com/blog](https://silencelaboratories.com/blog) — `en`, 967 tokens, 2 env hits — keywords: `preserving`×2
5. [https://silencelaboratories.com/usecases/anti-fraud](https://silencelaboratories.com/usecases/anti-fraud) — `en`, 711 tokens, 3 env hits — keywords: `preserving`×2, `erosion`×1
6. [https://silencelaboratories.com/usecases/stablecoin-payments](https://silencelaboratories.com/usecases/stablecoin-payments) — `en`, 302 tokens, 0 env hits
7. [https://silencelaboratories.com/silent-shard](https://silencelaboratories.com/silent-shard) — `en`, 258 tokens, 0 env hits
8. [https://silencelaboratories.com/usecases/open-finance](https://silencelaboratories.com/usecases/open-finance) — `en`, 354 tokens, 0 env hits
9. [https://silencelaboratories.com/events](https://silencelaboratories.com/events) — `en`, 203 tokens, 0 env hits
10. [https://silencelaboratories.com/usecases/private-apis](https://silencelaboratories.com/usecases/private-apis) — `en`, 247 tokens, 0 env hits
11. [https://silencelaboratories.com/research/publications](https://silencelaboratories.com/research/publications) — `en`, 178 tokens, 2 env hits — keywords: `preserving`×2
12. [https://silencelaboratories.com/research](https://silencelaboratories.com/research) — `en`, 256 tokens, 0 env hits
13. [https://silencelaboratories.com/post-quantum-mpc](https://silencelaboratories.com/post-quantum-mpc) — `en`, 482 tokens, 0 env hits
14. [https://silencelaboratories.com/ccvm](https://silencelaboratories.com/ccvm) — `en`, 157 tokens, 0 env hits
15. [https://silencelaboratories.com/pet-assessment](https://silencelaboratories.com/pet-assessment) — `en`, 835 tokens, 6 env hits — keywords: `preserving`×3, `environment`×2, `environments`×1

## Env-word breakdown (matched, in original language)

- `preserving` × 13
- `environment` × 2
- `erosion` × 1
- `environments` × 1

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
