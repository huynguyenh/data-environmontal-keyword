# Word Count Report: https://www.flyerone.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,991
- **env_word_count:** 18
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://flyerone.vc/](https://flyerone.vc/)

## Sources cited (pages crawled)

1. [https://flyerone.vc/](https://flyerone.vc/) — `en`, 264 tokens, 0 env hits
2. [https://flyerone.vc/about](https://flyerone.vc/about) — `en`, 660 tokens, 2 env hits — keywords: `sustainability`×2
3. [https://flyerone.vc/post/f1v-report-all-you-need-to-know-about-edtech-in-2024-infographics](https://flyerone.vc/post/f1v-report-all-you-need-to-know-about-edtech-in-2024-infographics) — `en`, 1,461 tokens, 4 env hits — keywords: `sustainability`×2, `climate`×1, `energy`×1
4. [https://flyerone.vc/post/podcasts-about-vc-tech](https://flyerone.vc/post/podcasts-about-vc-tech) — `en`, 995 tokens, 0 env hits
5. [https://flyerone.vc/portfolio](https://flyerone.vc/portfolio) — `en`, 705 tokens, 1 env hits — keywords: `natural`×1
6. [https://flyerone.vc/team](https://flyerone.vc/team) — `en`, 101 tokens, 0 env hits
7. [https://flyerone.vc/post](https://flyerone.vc/post) — `en`, 1,300 tokens, 0 env hits
8. [https://flyerone.vc/sfdr-disclosures](https://flyerone.vc/sfdr-disclosures) — `mixed`, 4 tokens, 0 env hits
9. [https://flyerone.vc/perks](https://flyerone.vc/perks) — `en`, 218 tokens, 0 env hits
10. [https://flyerone.vc/post/16-ai-tools-for-vcs-startups-to-get-more-productive-at-work](https://flyerone.vc/post/16-ai-tools-for-vcs-startups-to-get-more-productive-at-work) — `en`, 1,571 tokens, 0 env hits
11. [https://flyerone.vc/post/20-funds-backing-early-stage-cee-startups-check-size-track-record-industries](https://flyerone.vc/post/20-funds-backing-early-stage-cee-startups-check-size-track-record-industries) — `en`, 2,339 tokens, 8 env hits — keywords: `sustainability`×2, `energy`×2, `air`×1, `carbon`×1, `sustainable`×1, `environmental`×1
12. [https://flyerone.vc/post/chatgpt-prompts-to-make-you-more-productive](https://flyerone.vc/post/chatgpt-prompts-to-make-you-more-productive) — `en`, 1,217 tokens, 1 env hits — keywords: `preserve`×1
13. [https://flyerone.vc/post/f1v-survey-how-vcs-use-ai-for-investing-productivity-in-2024](https://flyerone.vc/post/f1v-survey-how-vcs-use-ai-for-investing-productivity-in-2024) — `en`, 1,437 tokens, 0 env hits
14. [https://flyerone.vc/post/how-startups-should-use-product-analytics](https://flyerone.vc/post/how-startups-should-use-product-analytics) — `en`, 1,123 tokens, 0 env hits
15. [https://flyerone.vc/post/web-summit-how-to-make-products-people-love](https://flyerone.vc/post/web-summit-how-to-make-products-people-love) — `en`, 596 tokens, 2 env hits — keywords: `sustainable`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 6
- `energy` × 3
- `climate` × 2
- `sustainable` × 2
- `natural` × 1
- `air` × 1
- `carbon` × 1
- `environmental` × 1
- `preserve` × 1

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
