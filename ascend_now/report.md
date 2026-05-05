# Word Count Report: https://www.ascendnow.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,357
- **env_word_count:** 20
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://ascendnow.org/](https://ascendnow.org/)

## Sources cited (pages crawled)

1. [https://ascendnow.org/](https://ascendnow.org/) — `en`, 1,106 tokens, 0 env hits
2. [https://ascendnow.org/college-admission-counseling/admission-counselling-uk-universities](https://ascendnow.org/college-admission-counseling/admission-counselling-uk-universities) — `en`, 1,501 tokens, 0 env hits
3. [https://ascendnow.org/college-admission-counselling/us-universities/dartmouth-college](https://ascendnow.org/college-admission-counselling/us-universities/dartmouth-college) — `en`, 1,744 tokens, 10 env hits — keywords: `environment`×7, `natural`×2, `environmental`×1
4. [https://ascendnow.org/college-admission-counseling/extracurricular-activities/build-an-app](https://ascendnow.org/college-admission-counseling/extracurricular-activities/build-an-app) — `en`, 1,213 tokens, 0 env hits
5. [https://ascendnow.org/college-admission-counseling/extracurricular-activities/investing-and-finance-program-for-kids](https://ascendnow.org/college-admission-counseling/extracurricular-activities/investing-and-finance-program-for-kids) — `en`, 1,159 tokens, 0 env hits
6. [https://ascendnow.org/college-admission-counseling/university-prep/student-program-guides](https://ascendnow.org/college-admission-counseling/university-prep/student-program-guides) — `en`, 206 tokens, 0 env hits
7. [https://ascendnow.org/college-admission-counseling/us-colleges](https://ascendnow.org/college-admission-counseling/us-colleges) — `en`, 1,957 tokens, 0 env hits
8. [https://ascendnow.org/college-admission-counseling/university-prep/sample-essays](https://ascendnow.org/college-admission-counseling/university-prep/sample-essays) — `en`, 156 tokens, 0 env hits
9. [https://ascendnow.org/college-admission-counselling/us-universities/ohio-state-university](https://ascendnow.org/college-admission-counselling/us-universities/ohio-state-university) — `en`, 1,677 tokens, 8 env hits — keywords: `environment`×5, `waste`×2, `sustainability`×1
10. [https://ascendnow.org/college-admission-counseling/top-uk-universities](https://ascendnow.org/college-admission-counseling/top-uk-universities) — `en`, 170 tokens, 0 env hits
11. [https://ascendnow.org/university-prep/essential-tips-for-writing-an-impressive-personal-statement-for-college-admissions](https://ascendnow.org/university-prep/essential-tips-for-writing-an-impressive-personal-statement-for-college-admissions) — `en`, 1,906 tokens, 0 env hits
12. [https://ascendnow.org/college-admission-counselling/us-universities/university-of-chicago](https://ascendnow.org/college-admission-counselling/us-universities/university-of-chicago) — `en`, 1,366 tokens, 2 env hits — keywords: `environment`×2
13. [https://ascendnow.org/college-admission-counseling/extracurricular-activities/entrepreneurship](https://ascendnow.org/college-admission-counseling/extracurricular-activities/entrepreneurship) — `en`, 904 tokens, 0 env hits
14. [https://ascendnow.org/college-admission-counseling/university-prep/quizzes](https://ascendnow.org/college-admission-counseling/university-prep/quizzes) — `en`, 240 tokens, 0 env hits
15. [https://ascendnow.org/college-admission-counseling/extracurricular-activities/book-publishing-for-kids](https://ascendnow.org/college-admission-counseling/extracurricular-activities/book-publishing-for-kids) — `en`, 1,052 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 14
- `natural` × 2
- `waste` × 2
- `environmental` × 1
- `sustainability` × 1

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
