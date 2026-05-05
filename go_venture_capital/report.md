# Word Count Report: https://www.govc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,644
- **env_word_count:** 46
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://govc.com/](https://govc.com/)

## Sources cited (pages crawled)

1. [https://govc.com/](https://govc.com/) — `en`, 308 tokens, 0 env hits
2. [https://govc.com/about](https://govc.com/about) — `en`, 260 tokens, 0 env hits
3. [https://govc.com/what-investors-should-understand-about-psychology](https://govc.com/what-investors-should-understand-about-psychology) — `en`, 912 tokens, 0 env hits
4. [https://govc.com/9-questions-to-expect-from-investors-about-your-startup](https://govc.com/9-questions-to-expect-from-investors-about-your-startup) — `en`, 1,308 tokens, 1 env hits — keywords: `air`×1
5. [https://govc.com/our-process](https://govc.com/our-process) — `en`, 202 tokens, 0 env hits
6. [https://govc.com/blog](https://govc.com/blog) — `en`, 390 tokens, 1 env hits — keywords: `environment`×1
7. [https://govc.com/how-to-sell-your-company-when-youre-emotionally-invested-fear-failure](https://govc.com/how-to-sell-your-company-when-youre-emotionally-invested-fear-failure) — `en`, 1,082 tokens, 1 env hits — keywords: `energy`×1
8. [https://govc.com/dunning-collections-solution](https://govc.com/dunning-collections-solution) — `en`, 838 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://govc.com/how-can-businesses-advertise-to-their-customers-without-being-intrusive](https://govc.com/how-can-businesses-advertise-to-their-customers-without-being-intrusive) — `en`, 901 tokens, 0 env hits
10. [https://govc.com/what-to-do-with-losses-on-cryptocurrency-in-2022](https://govc.com/what-to-do-with-losses-on-cryptocurrency-in-2022) — `en`, 979 tokens, 0 env hits
11. [https://govc.com/how-to-navigate-the-current-stock-market-volatility](https://govc.com/how-to-navigate-the-current-stock-market-volatility) — `en`, 925 tokens, 3 env hits — keywords: `environment`×3
12. [https://govc.com/elevate-your-investing-strategies](https://govc.com/elevate-your-investing-strategies) — `en`, 1,277 tokens, 0 env hits
13. [https://govc.com/seven-smart-ways-to-find-a-financial-advisor-for-your-needs](https://govc.com/seven-smart-ways-to-find-a-financial-advisor-for-your-needs) — `en`, 1,426 tokens, 0 env hits
14. [https://govc.com/the-best-financial-goals-for-2022](https://govc.com/the-best-financial-goals-for-2022) — `en`, 1,073 tokens, 0 env hits
15. [https://govc.com/climate-investing-what-is-it](https://govc.com/climate-investing-what-is-it) — `en`, 763 tokens, 39 env hits — keywords: `climate`×16, `carbon`×8, `energy`×6, `environmental`×3, `emissions`×2, `sustainable`×2, `emission`×1, `solar`×1

## Env-word breakdown (matched, in original language)

- `climate` × 16
- `carbon` × 8
- `energy` × 7
- `environment` × 4
- `sustainable` × 3
- `environmental` × 3
- `emissions` × 2
- `air` × 1
- `emission` × 1
- `solar` × 1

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
