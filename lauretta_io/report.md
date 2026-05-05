# Word Count Report: https://www.lauretta.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,657
- **env_word_count:** 22
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://lauretta.io/](https://lauretta.io/)

## Sources cited (pages crawled)

1. [https://lauretta.io/](https://lauretta.io/) — `en`, 648 tokens, 6 env hits — keywords: `environment`×2, `preserves`×2, `environments`×2
2. [https://lauretta.io/about](https://lauretta.io/about) — `en`, 527 tokens, 0 env hits
3. [https://lauretta.io/blog](https://lauretta.io/blog) — `en`, 172 tokens, 0 env hits
4. [https://lauretta.io/beyond-labs](https://lauretta.io/beyond-labs) — `en`, 467 tokens, 6 env hits — keywords: `environments`×6
5. [https://lauretta.io/beyond-guard](https://lauretta.io/beyond-guard) — `en`, 714 tokens, 0 env hits
6. [https://lauretta.io/beyond-retail](https://lauretta.io/beyond-retail) — `en`, 689 tokens, 1 env hits — keywords: `environments`×1
7. [https://lauretta.io/partners](https://lauretta.io/partners) — `en`, 109 tokens, 0 env hits
8. [https://lauretta.io/faq](https://lauretta.io/faq) — `en`, 204 tokens, 0 env hits
9. [https://lauretta.io/blog/insight-beyond-sight-homegrown-ai-company-lauretta-io-is-enhancing-retail-experiences-and-bolstering-security-in-singapore](https://lauretta.io/blog/insight-beyond-sight-homegrown-ai-company-lauretta-io-is-enhancing-retail-experiences-and-bolstering-security-in-singapore) — `en`, 954 tokens, 1 env hits — keywords: `environments`×1
10. [https://lauretta.io/blog/lauretta-ai-announces-groundbreaking-collaboration-with-tsa-to-enhance-video-analytics-technologies](https://lauretta.io/blog/lauretta-ai-announces-groundbreaking-collaboration-with-tsa-to-enhance-video-analytics-technologies) — `en`, 780 tokens, 0 env hits
11. [https://lauretta.io/blog/breaking-boundaries-lauretta-ai-llc-clinches-contract-with-awferx](https://lauretta.io/blog/breaking-boundaries-lauretta-ai-llc-clinches-contract-with-awferx) — `en`, 712 tokens, 8 env hits — keywords: `air`×7, `environment`×1
12. [https://lauretta.io/blog/lauretta-ai-joins-sentry-as-the-newest-industry-advisory-board-member](https://lauretta.io/blog/lauretta-ai-joins-sentry-as-the-newest-industry-advisory-board-member) — `en`, 567 tokens, 0 env hits
13. [https://lauretta.io/blog/lauretta-among-10-innovative-startups-at-gia-singapore-australia-market-accelerator-program](https://lauretta.io/blog/lauretta-among-10-innovative-startups-at-gia-singapore-australia-market-accelerator-program) — `en`, 271 tokens, 0 env hits
14. [https://lauretta.io/blog/lauretta-io-real-estate-innovation-festival-2022](https://lauretta.io/blog/lauretta-io-real-estate-innovation-festival-2022) — `en`, 210 tokens, 0 env hits
15. [https://lauretta.io/blog/lauretta-wins-dhs-contract-for-airport-self-screening-in-february-2021](https://lauretta.io/blog/lauretta-wins-dhs-contract-for-airport-self-screening-in-february-2021) — `en`, 633 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 10
- `air` × 7
- `environment` × 3
- `preserves` × 2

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
