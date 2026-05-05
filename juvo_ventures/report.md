# Word Count Report: https://juvovc.org

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,115
- **env_word_count:** 8
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://juvovc.org/](https://juvovc.org/)

## Sources cited (pages crawled)

1. [https://juvovc.org/](https://juvovc.org/) — `en`, 180 tokens, 0 env hits
2. [https://juvovc.org/impact](https://juvovc.org/impact) — `en`, 243 tokens, 0 env hits
3. [https://juvovc.org/22-23-impact-report](https://juvovc.org/22-23-impact-report) — `en`, 391 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://juvovc.org/team](https://juvovc.org/team) — `en`, 3,354 tokens, 4 env hits — keywords: `sustainable`×2, `environments`×1, `energy`×1
5. [https://juvovc.org/portfolio](https://juvovc.org/portfolio) — `en`, 1,229 tokens, 0 env hits
6. [https://juvovc.org/news-and-events](https://juvovc.org/news-and-events) — `en`, 742 tokens, 0 env hits
7. [https://juvovc.org/news-and-events/juvo-ventures-announced-as-gold-sponsor-at-utah-bankers-association-cra-conference-advancing-community-impact-and-inclusion](https://juvovc.org/news-and-events/juvo-ventures-announced-as-gold-sponsor-at-utah-bankers-association-cra-conference-advancing-community-impact-and-inclusion) — `en`, 393 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://juvovc.org/news-and-events/small-acts-big-impact-juvo-ventures-joins-justserve-org-to-support-days-for-girls](https://juvovc.org/news-and-events/small-acts-big-impact-juvo-ventures-joins-justserve-org-to-support-days-for-girls) — `en`, 272 tokens, 0 env hits
9. [https://juvovc.org/news-and-events/celebrating-our-community-of-founders-investors-and-impact-oriented-stakeholders-at-juvo-ventures](https://juvovc.org/news-and-events/celebrating-our-community-of-founders-investors-and-impact-oriented-stakeholders-at-juvo-ventures) — `en`, 137 tokens, 0 env hits
10. [https://juvovc.org/news-and-events/juvo-portfolio-company-orijin-acquires-honest-jobs](https://juvovc.org/news-and-events/juvo-portfolio-company-orijin-acquires-honest-jobs) — `en`, 274 tokens, 2 env hits — keywords: `sustainable`×2
11. [https://juvovc.org/news-and-events-wgu-labs-accelerator](https://juvovc.org/news-and-events-wgu-labs-accelerator) — `?`, 0 tokens, 0 env hits
12. [https://juvovc.org/news-and-events-wgu-labs](https://juvovc.org/news-and-events-wgu-labs) — `?`, 0 tokens, 0 env hits
13. [https://juvovc.org/news](https://juvovc.org/news) — `en`, 151 tokens, 0 env hits
14. [https://juvovc.org/interns](https://juvovc.org/interns) — `en`, 579 tokens, 0 env hits
15. [https://juvovc.org/scott-pulsipher](https://juvovc.org/scott-pulsipher) — `en`, 170 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `environments` × 1
- `energy` × 1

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
