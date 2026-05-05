# Word Count Report: https://www.eratani.co.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,341
- **env_word_count:** 71
- **env_orientation_raw:** 0.53%

## Multi-language alternates declared by site

- `en` → [https://eratani.co.id/en](https://eratani.co.id/en)

## Sources cited (pages crawled)

1. [https://eratani.co.id/en](https://eratani.co.id/en) — `en`, 724 tokens, 5 env hits — keywords: `sustainable`×4, `sustainability`×1
2. [https://eratani.co.id/en/about](https://eratani.co.id/en/about) — `en`, 740 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
3. [https://eratani.co.id/impact-report](https://eratani.co.id/impact-report) — `id`, 288 tokens, 0 env hits
4. [https://eratani.co.id/about](https://eratani.co.id/about) — `id`, 719 tokens, 0 env hits
5. [https://eratani.co.id/en/impact-report](https://eratani.co.id/en/impact-report) — `en`, 304 tokens, 7 env hits — keywords: `sustainable`×3, `environmental`×2, `sustainability`×2
6. [https://eratani.co.id/en/solution?tag=EraFarm](https://eratani.co.id/en/solution?tag=EraFarm) — `en`, 672 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `fertilizers`×1
7. [https://eratani.co.id/en/solution](https://eratani.co.id/en/solution) — `en`, 672 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `fertilizers`×1
8. [https://eratani.co.id/en/solution?tag=EraKios](https://eratani.co.id/en/solution?tag=EraKios) — `en`, 672 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `fertilizers`×1
9. [https://eratani.co.id/en/solution?tag=EraMarket](https://eratani.co.id/en/solution?tag=EraMarket) — `en`, 672 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `fertilizers`×1
10. [https://eratani.co.id/en/blog](https://eratani.co.id/en/blog) — `id`, 2,798 tokens, 6 env hits — keywords: `air`×5, `carbon`×1
11. [https://eratani.co.id/cdn-cgi/l/email-protection](https://eratani.co.id/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
12. [https://eratani.co.id/en/community-program](https://eratani.co.id/en/community-program) — `en`, 806 tokens, 23 env hits — keywords: `sustainable`×11, `water`×6, `environment`×2, `sustainability`×2, `natural`×1, `environmental`×1
13. [https://eratani.co.id/](https://eratani.co.id/) — `en`, 724 tokens, 5 env hits — keywords: `sustainable`×4, `sustainability`×1
14. [https://eratani.co.id/blog](https://eratani.co.id/blog) — `id`, 2,794 tokens, 6 env hits — keywords: `air`×5, `carbon`×1
15. [https://eratani.co.id/solution](https://eratani.co.id/solution) — `id`, 756 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 32
- `sustainability` × 11
- `air` × 10
- `water` × 6
- `fertilizers` × 4
- `environmental` × 3
- `carbon` × 2
- `environment` × 2
- `natural` × 1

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
