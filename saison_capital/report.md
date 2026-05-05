# Word Count Report: https://www.saisoncapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,980
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://saisoncapital.com/](https://saisoncapital.com/)

## Sources cited (pages crawled)

1. [https://saisoncapital.com/](https://saisoncapital.com/) — `en`, 414 tokens, 0 env hits
2. [https://saisoncapital.com/about](https://saisoncapital.com/about) — `en`, 330 tokens, 0 env hits
3. [https://saisoncapital.com/portfolio](https://saisoncapital.com/portfolio) — `en`, 43 tokens, 0 env hits
4. [https://saisoncapital.com/entrepass-partner](https://saisoncapital.com/entrepass-partner) — `en`, 407 tokens, 0 env hits
5. [https://saisoncapital.com/latest-news](https://saisoncapital.com/latest-news) — `en`, 1,998 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
6. [https://saisoncapital.com/our-thinking](https://saisoncapital.com/our-thinking) — `en`, 782 tokens, 2 env hits — keywords: `solar`×1, `waste`×1
7. [https://saisoncapital.com/tokenization-indonesia](https://saisoncapital.com/tokenization-indonesia) — `en`, 79 tokens, 0 env hits
8. [https://saisoncapital.com/blog](https://saisoncapital.com/blog) — `en`, 196 tokens, 0 env hits
9. [https://saisoncapital.com/post/lp-strategies-ownership-fund-size-and-emerging-gps](https://saisoncapital.com/post/lp-strategies-ownership-fund-size-and-emerging-gps) — `en`, 1,324 tokens, 0 env hits
10. [https://saisoncapital.com/post/distribution-supply-chain-financing-in-india-saison-capital](https://saisoncapital.com/post/distribution-supply-chain-financing-in-india-saison-capital) — `en`, 1,748 tokens, 0 env hits
11. [https://saisoncapital.com/post/we-built-seacosystem-com-and-discovered-the-problem-of-talent-freshness](https://saisoncapital.com/post/we-built-seacosystem-com-and-discovered-the-problem-of-talent-freshness) — `en`, 1,267 tokens, 0 env hits
12. [https://saisoncapital.com/post/net-irr-calculator](https://saisoncapital.com/post/net-irr-calculator) — `en`, 363 tokens, 0 env hits
13. [https://saisoncapital.com/post/the-what-do-i-need-to-believe-sales-fundraising-trick](https://saisoncapital.com/post/the-what-do-i-need-to-believe-sales-fundraising-trick) — `en`, 556 tokens, 0 env hits
14. [https://saisoncapital.com/post/what-you-need-as-a-vc-benchmarking-skills-across-venture-capital-jobs-titles](https://saisoncapital.com/post/what-you-need-as-a-vc-benchmarking-skills-across-venture-capital-jobs-titles) — `en`, 419 tokens, 0 env hits
15. [https://saisoncapital.com/post/an-introduction-to-embedded-finance](https://saisoncapital.com/post/an-introduction-to-embedded-finance) — `en`, 1,054 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `sustainability` × 1
- `solar` × 1
- `waste` × 1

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
