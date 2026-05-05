# Word Count Report: https://www.elevarm.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,835
- **env_word_count:** 76
- **env_orientation_raw:** 0.70%

## Multi-language alternates declared by site

- `en` → [https://elevarm.com/](https://elevarm.com/)

## Sources cited (pages crawled)

1. [https://elevarm.com/](https://elevarm.com/) — `en`, 857 tokens, 18 env hits — keywords: `sustainable`×8, `sustainability`×4, `waste`×2, `environment`×2, `fertilizers`×1, `fertilizer`×1
2. [https://elevarm.com/impact](https://elevarm.com/impact) — `en`, 1,102 tokens, 17 env hits — keywords: `sustainability`×8, `sustainable`×5, `water`×2, `environment`×1, `environmental`×1
3. [https://elevarm.com/impact-and-sustainability](https://elevarm.com/impact-and-sustainability) — `en`, 1,102 tokens, 17 env hits — keywords: `sustainability`×8, `sustainable`×5, `water`×2, `environment`×1, `environmental`×1
4. [https://elevarm.com/impacts](https://elevarm.com/impacts) — `en`, 1,102 tokens, 17 env hits — keywords: `sustainability`×8, `sustainable`×5, `water`×2, `environment`×1, `environmental`×1
5. [https://elevarm.com/services](https://elevarm.com/services) — `en`, 757 tokens, 2 env hits — keywords: `sustainability`×1, `air`×1
6. [https://elevarm.com/blog](https://elevarm.com/blog) — `id`, 268 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://elevarm.com/term-conditions](https://elevarm.com/term-conditions) — `en`, 4,293 tokens, 0 env hits
8. [https://elevarm.com/blog?category=all-posts&page=1](https://elevarm.com/blog?category=all-posts&page=1) — `id`, 268 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://elevarm.com/blog?category=berita&page=1](https://elevarm.com/blog?category=berita&page=1) — `id`, 255 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://elevarm.com/blog?category=cerita-petani&page=1](https://elevarm.com/blog?category=cerita-petani&page=1) — `id`, 155 tokens, 0 env hits
11. [https://elevarm.com/blog?category=tips-tani&page=1](https://elevarm.com/blog?category=tips-tani&page=1) — `id`, 285 tokens, 0 env hits
12. [https://elevarm.com/faq](https://elevarm.com/faq) — `en`, 391 tokens, 2 env hits — keywords: `sustainable`×2

## Env-word breakdown (matched, in original language)

- `sustainability` × 32
- `sustainable` × 25
- `water` × 6
- `environment` × 5
- `environmental` × 3
- `waste` × 2
- `fertilizers` × 1
- `fertilizer` × 1
- `air` × 1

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
