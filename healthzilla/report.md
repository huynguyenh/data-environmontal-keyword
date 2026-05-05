# Word Count Report: https://www.healthzilla.ai

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,706
- **env_word_count:** 13
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://healthzilla.ai/](https://healthzilla.ai/)

## Sources cited (pages crawled)

1. [https://healthzilla.ai/](https://healthzilla.ai/) — `en`, 396 tokens, 3 env hits — keywords: `sustainable`×3
2. [https://healthzilla.ai/about-us](https://healthzilla.ai/about-us) — `en`, 1,307 tokens, 0 env hits
3. [https://healthzilla.ai/news](https://healthzilla.ai/news) — `en`, 1,038 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://healthzilla.ai/organizations](https://healthzilla.ai/organizations) — `?`, 0 tokens, 0 env hits
5. [https://healthzilla.ai/science](https://healthzilla.ai/science) — `en`, 1,642 tokens, 4 env hits — keywords: `air`×2, `energy`×1, `water`×1
6. [https://healthzilla.ai/fororganizations](https://healthzilla.ai/fororganizations) — `en`, 936 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://healthzilla.ai/homepage](https://healthzilla.ai/homepage) — `en`, 468 tokens, 0 env hits
8. [https://healthzilla.ai/forhealthandfitness](https://healthzilla.ai/forhealthandfitness) — `en`, 1,080 tokens, 0 env hits
9. [https://healthzilla.ai/podcast](https://healthzilla.ai/podcast) — `en`, 1,971 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://healthzilla.ai/search](https://healthzilla.ai/search) — `en`, 9 tokens, 0 env hits
11. [https://healthzilla.ai/zilla-blog](https://healthzilla.ai/zilla-blog) — `en`, 1,589 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
12. [https://healthzilla.ai/for-business](https://healthzilla.ai/for-business) — `en`, 936 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://healthzilla.ai/insurance-companies](https://healthzilla.ai/insurance-companies) — `en`, 1,394 tokens, 0 env hits
14. [https://healthzilla.ai/support](https://healthzilla.ai/support) — `en`, 31 tokens, 0 env hits
15. [https://healthzilla.ai/zilla-blog/2020/2/2/how-to-finally-succeed-with-your-new-years-resolution-in-2020](https://healthzilla.ai/zilla-blog/2020/2/2/how-to-finally-succeed-with-your-new-years-resolution-in-2020) — `en`, 909 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `air` × 2
- `energy` × 2
- `water` × 1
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
