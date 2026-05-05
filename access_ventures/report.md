# Word Count Report: https://www.accessventures.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,393
- **env_word_count:** 45
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://accessventures.org/](https://accessventures.org/)

## Sources cited (pages crawled)

1. [https://accessventures.org/](https://accessventures.org/) — `en`, 349 tokens, 2 env hits — keywords: `environmental`×1, `sustainability`×1
2. [https://accessventures.org/investing-your-values](https://accessventures.org/investing-your-values) — `en`, 1,579 tokens, 0 env hits
3. [https://accessventures.org/about](https://accessventures.org/about) — `en`, 575 tokens, 2 env hits — keywords: `environmental`×1, `sustainability`×1
4. [https://accessventures.org/past-projects1/ethic](https://accessventures.org/past-projects1/ethic) — `en`, 193 tokens, 0 env hits
5. [https://accessventures.org/our-portfolio/ethic](https://accessventures.org/our-portfolio/ethic) — `en`, 1,917 tokens, 31 env hits — keywords: `sustainable`×13, `environment`×5, `energy`×4, `environmental`×3, `sustainability`×3, `natural`×2, `climate`×1
6. [https://accessventures.org/blog?category=Defining+Mission-Aligned+Strategy](https://accessventures.org/blog?category=Defining+Mission-Aligned+Strategy) — `en`, 735 tokens, 0 env hits
7. [https://accessventures.org/blog?category=Investing+Your+Values](https://accessventures.org/blog?category=Investing+Your+Values) — `en`, 2,107 tokens, 3 env hits — keywords: `water`×3
8. [https://accessventures.org/blog?offset=1592253039908&category=Investing+Your+Values](https://accessventures.org/blog?offset=1592253039908&category=Investing+Your+Values) — `en`, 313 tokens, 0 env hits
9. [https://accessventures.org/blog?offset=1581443546516&reversePaginate=true&category=Investing+Your+Values](https://accessventures.org/blog?offset=1581443546516&reversePaginate=true&category=Investing+Your+Values) — `en`, 2,107 tokens, 3 env hits — keywords: `water`×3
10. [https://accessventures.org/our-approach](https://accessventures.org/our-approach) — `en`, 206 tokens, 0 env hits
11. [https://accessventures.org/building-systems](https://accessventures.org/building-systems) — `en`, 1,206 tokens, 2 env hits — keywords: `ecology`×2
12. [https://accessventures.org/blog?category=Designing+Mission-Aligned+Strategy](https://accessventures.org/blog?category=Designing+Mission-Aligned+Strategy) — `en`, 264 tokens, 0 env hits
13. [https://accessventures.org/manifesto](https://accessventures.org/manifesto) — `en`, 437 tokens, 2 env hits — keywords: `sustainability`×2
14. [https://accessventures.org/av-foundation](https://accessventures.org/av-foundation) — `en`, 386 tokens, 0 env hits
15. [https://accessventures.org/newsletter](https://accessventures.org/newsletter) — `en`, 19 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 13
- `sustainability` × 7
- `water` × 6
- `environmental` × 5
- `environment` × 5
- `energy` × 4
- `natural` × 2
- `ecology` × 2
- `climate` × 1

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
