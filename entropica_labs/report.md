# Word Count Report: https://www.entropicalabs.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 8
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,662
- **env_word_count:** 12
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://entropicalabs.com/](https://entropicalabs.com/)

## Sources cited (pages crawled)

1. [https://entropicalabs.com/](https://entropicalabs.com/) — `en`, 543 tokens, 0 env hits
2. [https://entropicalabs.com/technology](https://entropicalabs.com/technology) — `en`, 574 tokens, 3 env hits — keywords: `environment`×2, `preserve`×1
3. [https://entropicalabs.com/news](https://entropicalabs.com/news) — `en`, 692 tokens, 1 env hits — keywords: `environment`×1
4. [https://entropicalabs.com/team](https://entropicalabs.com/team) — `en`, 2,220 tokens, 1 env hits — keywords: `natural`×1
5. [https://entropicalabs.com/cdn-cgi/l/email-protection](https://entropicalabs.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://entropicalabs.com/news/2024-08-fault-tolerant-embedding-of-quantum-circuits-on-hardware-architectures-via-swap-gates](https://entropicalabs.com/news/2024-08-fault-tolerant-embedding-of-quantum-circuits-on-hardware-architectures-via-swap-gates) — `en`, 1,439 tokens, 4 env hits — keywords: `preserves`×2, `preserve`×1, `preservation`×1
7. [https://entropicalabs.com/news/2024-07-compiling-stabilizer-circuits-for-quantum-error-correction](https://entropicalabs.com/news/2024-07-compiling-stabilizer-circuits-for-quantum-error-correction) — `en`, 1,591 tokens, 0 env hits
8. [https://entropicalabs.com/news/2022-11-implementing-real-world-optimisation-use-cases-in-state-of-the-art-quantum-devices](https://entropicalabs.com/news/2022-11-implementing-real-world-optimisation-use-cases-in-state-of-the-art-quantum-devices) — `en`, 1,571 tokens, 2 env hits — keywords: `water`×2
9. [https://entropicalabs.com/news/2022-06-quantum-computing-on-a-budget](https://entropicalabs.com/news/2022-06-quantum-computing-on-a-budget) — `en`, 2,032 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `preserve` × 2
- `natural` × 2
- `preserves` × 2
- `water` × 2
- `preservation` × 1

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
