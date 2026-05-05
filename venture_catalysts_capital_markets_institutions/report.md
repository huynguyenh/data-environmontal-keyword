# Word Count Report: https://www.venturecatalysts.in

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,929
- **env_word_count:** 7
- **env_orientation_raw:** 0.10%

## Sources cited (pages crawled)

1. [https://venturecatalysts.in/](https://venturecatalysts.in/) — `en`, 512 tokens, 0 env hits
2. [https://venturecatalysts.in/about-us.php](https://venturecatalysts.in/about-us.php) — `en`, 333 tokens, 0 env hits
3. [https://venturecatalysts.in/what-would-be-the-impact-of-angel-investing-on-the-fintech-sector.php](https://venturecatalysts.in/what-would-be-the-impact-of-angel-investing-on-the-fintech-sector.php) — `en`, 702 tokens, 0 env hits
4. [https://venturecatalysts.in/are-seed-investors-in-india-more-curious-about-bootstrapped-startups.php](https://venturecatalysts.in/are-seed-investors-in-india-more-curious-about-bootstrapped-startups.php) — `en`, 646 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
5. [https://venturecatalysts.in/cdn-cgi/l/email-protection](https://venturecatalysts.in/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://venturecatalysts.in/people.php](https://venturecatalysts.in/people.php) — `en`, 64 tokens, 0 env hits
7. [https://venturecatalysts.in/index.php](https://venturecatalysts.in/index.php) — `en`, 512 tokens, 0 env hits
8. [https://venturecatalysts.in/portfolio.php](https://venturecatalysts.in/portfolio.php) — `en`, 49 tokens, 0 env hits
9. [https://venturecatalysts.in/news.php](https://venturecatalysts.in/news.php) — `en`, 146 tokens, 1 env hits — keywords: `solar`×1
10. [https://venturecatalysts.in/blog.php](https://venturecatalysts.in/blog.php) — `en`, 541 tokens, 1 env hits — keywords: `water`×1
11. [https://venturecatalysts.in/the-agritech-sector-in-india-industry-overview-and-angel-investing-opportunities.php](https://venturecatalysts.in/the-agritech-sector-in-india-industry-overview-and-angel-investing-opportunities.php) — `en`, 701 tokens, 0 env hits
12. [https://venturecatalysts.in/shaping-the-future-with-tech-driven-startups-in-the-post-covid-world.php](https://venturecatalysts.in/shaping-the-future-with-tech-driven-startups-in-the-post-covid-world.php) — `en`, 695 tokens, 2 env hits — keywords: `sustainable`×1, `ecologically`×1
13. [https://venturecatalysts.in/angel-investors-thriving-in-the-indian-startup-ecosystem.php](https://venturecatalysts.in/angel-investors-thriving-in-the-indian-startup-ecosystem.php) — `en`, 680 tokens, 1 env hits — keywords: `water`×1
14. [https://venturecatalysts.in/qualities-of-startups-that-angel-investors-should-consider.php](https://venturecatalysts.in/qualities-of-startups-that-angel-investors-should-consider.php) — `en`, 684 tokens, 0 env hits
15. [https://venturecatalysts.in/reasons-why-you-need-an-angel-investment-in-india.php](https://venturecatalysts.in/reasons-why-you-need-an-angel-investment-in-india.php) — `en`, 664 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `water` × 2
- `sustainability` × 1
- `solar` × 1
- `ecologically` × 1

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
