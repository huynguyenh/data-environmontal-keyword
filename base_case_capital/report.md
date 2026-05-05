# Word Count Report: https://www.basecase.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 36,661
- **env_word_count:** 84
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://basecase.vc/](https://basecase.vc/)

## Sources cited (pages crawled)

1. [https://basecase.vc/](https://basecase.vc/) — `en`, 268 tokens, 0 env hits
2. [https://basecase.vc/blog](https://basecase.vc/blog) — `en`, 159 tokens, 0 env hits
3. [https://basecase.vc/blog/streaming-halloween](https://basecase.vc/blog/streaming-halloween) — `en`, 2,665 tokens, 1 env hits — keywords: `environment`×1
4. [https://basecase.vc/ghostbusters](https://basecase.vc/ghostbusters) — `en`, 196 tokens, 0 env hits
5. [https://basecase.vc/blog/understanding-untranslatability](https://basecase.vc/blog/understanding-untranslatability) — `en`, 1,717 tokens, 4 env hits — keywords: `preserve`×1, `environment-specific`×1, `environment`×1, `climate`×1
6. [https://basecase.vc/lexiconic](https://basecase.vc/lexiconic) — `en`, 22,706 tokens, 70 env hits — keywords: `energy`×17, `water`×13, `environment`×8, `environments`×8, `natural`×4, `air`×4, `water-based`×2, `waters`×2, `preserving`×2, `environmental`×2, `wasting`×2, `waste`×2, `climate`×2, `sustainable`×2
7. [https://basecase.vc/blog/reading-aloud](https://basecase.vc/blog/reading-aloud) — `en`, 1,041 tokens, 2 env hits — keywords: `energy`×2
8. [https://basecase.vc/blog/scaling-booklist](https://basecase.vc/blog/scaling-booklist) — `en`, 1,552 tokens, 1 env hits — keywords: `wasting`×1
9. [https://basecase.vc/booklist](https://basecase.vc/booklist) — `et`, 1 tokens, 0 env hits
10. [https://basecase.vc/blog/unpacking-mcp](https://basecase.vc/blog/unpacking-mcp) — `en`, 1,390 tokens, 2 env hits — keywords: `environment`×2
11. [https://basecase.vc/blog/group-chat](https://basecase.vc/blog/group-chat) — `en`, 3,435 tokens, 4 env hits — keywords: `energy`×1, `preserves`×1, `natural`×1, `environment`×1
12. [https://basecase.vc/blog/securing-snake](https://basecase.vc/blog/securing-snake) — `en`, 1,531 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 20
- `environment` × 13
- `water` × 13
- `environments` × 8
- `natural` × 5
- `air` × 4
- `climate` × 3
- `wasting` × 3
- `water-based` × 2
- `waters` × 2
- `preserving` × 2
- `environmental` × 2
- `waste` × 2
- `sustainable` × 2
- `preserve` × 1
- `environment-specific` × 1
- `preserves` × 1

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
