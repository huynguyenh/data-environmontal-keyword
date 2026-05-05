# Word Count Report: https://www.holoslifesciences.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,380
- **env_word_count:** 6
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://holoslifesciences.com/](https://holoslifesciences.com/)

## Sources cited (pages crawled)

1. [https://holoslifesciences.com/](https://holoslifesciences.com/) — `en`, 174 tokens, 0 env hits
2. [https://holoslifesciences.com/about](https://holoslifesciences.com/about) — `en`, 245 tokens, 1 env hits — keywords: `environmental`×1
3. [https://holoslifesciences.com/about-holos-1](https://holoslifesciences.com/about-holos-1) — `en`, 74 tokens, 0 env hits
4. [https://holoslifesciences.com/about-holos-1/2019/2/11/tkuwkyaidputlz1ynvvosiirzp5o4j](https://holoslifesciences.com/about-holos-1/2019/2/11/tkuwkyaidputlz1ynvvosiirzp5o4j) — `en`, 74 tokens, 0 env hits
5. [https://holoslifesciences.com/about-holos-1/2019/2/11/k4o4ovwjykbpxbqltsf8k9poar7hyh](https://holoslifesciences.com/about-holos-1/2019/2/11/k4o4ovwjykbpxbqltsf8k9poar7hyh) — `en`, 74 tokens, 0 env hits
6. [https://holoslifesciences.com/about-holos-1/chi0nyykm4x6wwc4u2424rwuhuzi0o](https://holoslifesciences.com/about-holos-1/chi0nyykm4x6wwc4u2424rwuhuzi0o) — `en`, 74 tokens, 0 env hits
7. [https://holoslifesciences.com/who-we-are-1](https://holoslifesciences.com/who-we-are-1) — `en`, 830 tokens, 0 env hits
8. [https://holoslifesciences.com/our-science](https://holoslifesciences.com/our-science) — `en`, 157 tokens, 1 env hits — keywords: `environmental`×1
9. [https://holoslifesciences.com/epigenetics](https://holoslifesciences.com/epigenetics) — `en`, 157 tokens, 3 env hits — keywords: `environmental`×3
10. [https://holoslifesciences.com/research](https://holoslifesciences.com/research) — `en`, 599 tokens, 0 env hits
11. [https://holoslifesciences.com/news](https://holoslifesciences.com/news) — `en`, 540 tokens, 0 env hits
12. [https://holoslifesciences.com/search](https://holoslifesciences.com/search) — `es`, 5 tokens, 0 env hits
13. [https://holoslifesciences.com/home](https://holoslifesciences.com/home) — `en`, 174 tokens, 0 env hits
14. [https://holoslifesciences.com/our-beliefs-1](https://holoslifesciences.com/our-beliefs-1) — `en`, 86 tokens, 1 env hits — keywords: `environmental`×1
15. [https://holoslifesciences.com/episwitch](https://holoslifesciences.com/episwitch) — `en`, 117 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 6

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
