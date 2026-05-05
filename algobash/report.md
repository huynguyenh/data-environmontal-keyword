# Word Count Report: https://www.algobash.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,777
- **env_word_count:** 12
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://www.algobash.com/en/](https://www.algobash.com/en/)
- `id` → [https://www.algobash.com/id/](https://www.algobash.com/id/)

## Sources cited (pages crawled)

1. [https://algobash.com/en](https://algobash.com/en) — `en`, 928 tokens, 0 env hits
2. [https://algobash.com/en/ai-efficiency-business-ethics](https://algobash.com/en/ai-efficiency-business-ethics) — `en`, 742 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://algobash.com/en/how-do-women-impact-your-tech-team](https://algobash.com/en/how-do-women-impact-your-tech-team) — `en`, 939 tokens, 0 env hits
4. [https://algobash.com/en/employee-turnover-introduction-what-are-the-causes-and-impacts](https://algobash.com/en/employee-turnover-introduction-what-are-the-causes-and-impacts) — `en`, 1,089 tokens, 3 env hits — keywords: `environment`×2, `natural`×1
5. [https://algobash.com/en/misconceptions-about-pre-employment-tests](https://algobash.com/en/misconceptions-about-pre-employment-tests) — `en`, 997 tokens, 0 env hits
6. [https://algobash.com/en/coding-test-tips-5-small-things-that-have-a-big-impact-on-your-coding-test](https://algobash.com/en/coding-test-tips-5-small-things-that-have-a-big-impact-on-your-coding-test) — `en`, 1,335 tokens, 0 env hits
7. [https://algobash.com/en/9-things-about-coding-tests-you-may-not-have-known](https://algobash.com/en/9-things-about-coding-tests-you-may-not-have-known) — `en`, 791 tokens, 0 env hits
8. [https://algobash.com/en/top-misconceptions-about-coding-tests](https://algobash.com/en/top-misconceptions-about-coding-tests) — `en`, 850 tokens, 0 env hits
9. [https://algobash.com/en/all-about-mbti-test](https://algobash.com/en/all-about-mbti-test) — `en`, 1,010 tokens, 3 env hits — keywords: `environment`×2, `energy`×1
10. [https://algobash.com/en/layoff-impact-on-employees](https://algobash.com/en/layoff-impact-on-employees) — `en`, 798 tokens, 0 env hits
11. [https://algobash.com/en/layoff-impact-on-employees-and-recruitment](https://algobash.com/en/layoff-impact-on-employees-and-recruitment) — `en`, 827 tokens, 0 env hits
12. [https://algobash.com/en/layoff-impact-on-employees-2](https://algobash.com/en/layoff-impact-on-employees-2) — `en`, 742 tokens, 1 env hits — keywords: `environment`×1
13. [https://algobash.com/en/solutions/information-technology](https://algobash.com/en/solutions/information-technology) — `en`, 426 tokens, 1 env hits — keywords: `environment`×1
14. [https://algobash.com/en/solutions/public-sector-bumn-hiring](https://algobash.com/en/solutions/public-sector-bumn-hiring) — `en`, 660 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
15. [https://algobash.com/en/products/ai-interview](https://algobash.com/en/products/ai-interview) — `en`, 643 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `natural` × 2
- `sustainable` × 1
- `energy` × 1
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
