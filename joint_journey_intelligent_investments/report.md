# Word Count Report: https://jj.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,654
- **env_word_count:** 17
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://jj.capital/](https://jj.capital/)

## Sources cited (pages crawled)

1. [https://jj.capital/](https://jj.capital/) — `en`, 222 tokens, 1 env hits — keywords: `energy`×1
2. [https://jj.capital/about](https://jj.capital/about) — `en`, 268 tokens, 1 env hits — keywords: `energy`×1
3. [https://jj.capital/portfolio](https://jj.capital/portfolio) — `en`, 3,859 tokens, 5 env hits — keywords: `energy`×2, `eco-friendly`×1, `energy-efficient`×1, `water-plasma`×1
4. [https://jj.capital/tpost/2dhoysnzn1-joint-journey-suspends-reviewing-new-app](https://jj.capital/tpost/2dhoysnzn1-joint-journey-suspends-reviewing-new-app) — `en`, 116 tokens, 0 env hits
5. [https://jj.capital/news](https://jj.capital/news) — `en`, 4 tokens, 0 env hits
6. [https://jj.capital/corporate-e-learning](https://jj.capital/corporate-e-learning) — `en`, 983 tokens, 2 env hits — keywords: `energy`×1, `waste`×1
7. [https://jj.capital/portfolio-startup-case-brickit](https://jj.capital/portfolio-startup-case-brickit) — `en`, 1,090 tokens, 0 env hits
8. [https://jj.capital/openai-and-chatgpt-is-a-revolution](https://jj.capital/openai-and-chatgpt-is-a-revolution) — `en`, 1,260 tokens, 0 env hits
9. [https://jj.capital/portfolio-startup-case-incymo-ai](https://jj.capital/portfolio-startup-case-incymo-ai) — `en`, 1,622 tokens, 0 env hits
10. [https://jj.capital/ai-in-medical-imaging-challenges-and-perspectives](https://jj.capital/ai-in-medical-imaging-challenges-and-perspectives) — `en`, 1,677 tokens, 0 env hits
11. [https://jj.capital/portfolio-startup-case-inspace](https://jj.capital/portfolio-startup-case-inspace) — `en`, 1,403 tokens, 1 env hits — keywords: `wasting`×1
12. [https://jj.capital/portfolio-startup-case-donut-lab](https://jj.capital/portfolio-startup-case-donut-lab) — `en`, 1,732 tokens, 1 env hits — keywords: `waste`×1
13. [https://jj.capital/vc-is-not-broken-when-you-make-it-right](https://jj.capital/vc-is-not-broken-when-you-make-it-right) — `en`, 1,191 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
14. [https://jj.capital/portfolio-startup-case-whizz](https://jj.capital/portfolio-startup-case-whizz) — `en`, 1,223 tokens, 4 env hits — keywords: `sustainable`×3, `energy`×1
15. [https://jj.capital/investors-more-than-just-money](https://jj.capital/investors-more-than-just-money) — `en`, 1,004 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 7
- `sustainable` × 3
- `waste` × 2
- `eco-friendly` × 1
- `energy-efficient` × 1
- `water-plasma` × 1
- `wasting` × 1
- `environment` × 1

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
