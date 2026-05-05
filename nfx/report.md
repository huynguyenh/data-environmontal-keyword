# Word Count Report: https://www.nfx.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 22,297
- **env_word_count:** 13
- **env_orientation_raw:** 0.06%

## Sources cited (pages crawled)

1. [https://nfx.com/](https://nfx.com/) — `en`, 580 tokens, 0 env hits
2. [https://nfx.com/about](https://nfx.com/about) — `en`, 588 tokens, 0 env hits
3. [https://nfx.com/post/truth-about-data-network-effects](https://nfx.com/post/truth-about-data-network-effects) — `en`, 2,868 tokens, 0 env hits
4. [https://nfx.com/post/10-years-about-market-networks](https://nfx.com/post/10-years-about-market-networks) — `en`, 1,682 tokens, 0 env hits
5. [https://nfx.com/masterclass?utm_source=nfx-home](https://nfx.com/masterclass?utm_source=nfx-home) — `en`, 1,007 tokens, 1 env hits — keywords: `air`×1
6. [https://nfx.com/post/stack-above-the-cloud](https://nfx.com/post/stack-above-the-cloud) — `en`, 2,211 tokens, 3 env hits — keywords: `water`×3
7. [https://nfx.com/post/infinite-game](https://nfx.com/post/infinite-game) — `en`, 2,254 tokens, 1 env hits — keywords: `water`×1
8. [https://nfx.com/library/psychology](https://nfx.com/library/psychology) — `en`, 519 tokens, 0 env hits
9. [https://nfx.com/post/agi-is-here](https://nfx.com/post/agi-is-here) — `en`, 1,548 tokens, 2 env hits — keywords: `natural`×1, `water`×1
10. [https://nfx.com/library/network-effects](https://nfx.com/library/network-effects) — `en`, 535 tokens, 0 env hits
11. [https://nfx.com/masterclass](https://nfx.com/masterclass) — `en`, 1,007 tokens, 1 env hits — keywords: `air`×1
12. [https://nfx.com/post/ai-bigger-than-saas](https://nfx.com/post/ai-bigger-than-saas) — `en`, 1,984 tokens, 0 env hits
13. [https://nfx.com/team](https://nfx.com/team) — `en`, 102 tokens, 0 env hits
14. [https://nfx.com/post/ports-roads-rails-orbits](https://nfx.com/post/ports-roads-rails-orbits) — `en`, 2,790 tokens, 1 env hits — keywords: `solar`×1
15. [https://nfx.com/post/software-with-a-soul](https://nfx.com/post/software-with-a-soul) — `en`, 2,622 tokens, 4 env hits — keywords: `water`×2, `natural`×1, `environments`×1

## Env-word breakdown (matched, in original language)

- `water` × 7
- `air` × 2
- `natural` × 2
- `solar` × 1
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
