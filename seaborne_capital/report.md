# Word Count Report: https://www.seabornecap.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,343
- **env_word_count:** 9
- **env_orientation_raw:** 0.67%

## Multi-language alternates declared by site

- `en` → [https://seabornecap.com/](https://seabornecap.com/)

## Sources cited (pages crawled)

1. [https://seabornecap.com/](https://seabornecap.com/) — `en`, 470 tokens, 4 env hits — keywords: `water`×3, `environments`×1
2. [https://seabornecap.com/portfolio](https://seabornecap.com/portfolio) — `en`, 440 tokens, 5 env hits — keywords: `water`×3, `sustainable`×2
3. [https://seabornecap.com/blog-posts/founders-launchpad-unveils-second-cohort-of-five-ph-startups](https://seabornecap.com/blog-posts/founders-launchpad-unveils-second-cohort-of-five-ph-startups) — `?`, 0 tokens, 0 env hits
4. [https://seabornecap.com/press](https://seabornecap.com/press) — `en`, 116 tokens, 0 env hits
5. [https://seabornecap.com/funds](https://seabornecap.com/funds) — `en`, 89 tokens, 0 env hits
6. [https://seabornecap.com/blog-posts/gushwork-ai-raises-2m-led-by-lightspeed-to-outsource-business-tasks-to-workforces-trained-in-ai](https://seabornecap.com/blog-posts/gushwork-ai-raises-2m-led-by-lightspeed-to-outsource-business-tasks-to-workforces-trained-in-ai) — `?`, 0 tokens, 0 env hits
7. [https://seabornecap.com/order-confirmation](https://seabornecap.com/order-confirmation) — `en`, 1 tokens, 0 env hits
8. [https://seabornecap.com/paypal-checkout](https://seabornecap.com/paypal-checkout) — `en`, 1 tokens, 0 env hits
9. [https://seabornecap.com/blog-posts-categories/founders-launchpad](https://seabornecap.com/blog-posts-categories/founders-launchpad) — `en`, 69 tokens, 0 env hits
10. [https://seabornecap.com/blog-posts-categories/gush](https://seabornecap.com/blog-posts-categories/gush) — `en`, 68 tokens, 0 env hits
11. [https://seabornecap.com/blog-posts/lightspeed-leads-pre-seed-funding-round-for-gushwork-ai](https://seabornecap.com/blog-posts/lightspeed-leads-pre-seed-funding-round-for-gushwork-ai) — `?`, 0 tokens, 0 env hits
12. [https://seabornecap.com/press?857deccc_page=2](https://seabornecap.com/press?857deccc_page=2) — `en`, 89 tokens, 0 env hits
13. [https://seabornecap.com/blog-posts/startup-incubator-announced-its-first-ever-cohort](https://seabornecap.com/blog-posts/startup-incubator-announced-its-first-ever-cohort) — `?`, 0 tokens, 0 env hits
14. [https://seabornecap.com/blog-posts/founders-launchpad-to-boost-phl-startup-ecosystem-with-unparalleled-support-and-resources](https://seabornecap.com/blog-posts/founders-launchpad-to-boost-phl-startup-ecosystem-with-unparalleled-support-and-resources) — `?`, 0 tokens, 0 env hits
15. [https://seabornecap.com/blog-posts/founders-launchpad-initiates-12-week-incubation-program-for-ph-startups](https://seabornecap.com/blog-posts/founders-launchpad-initiates-12-week-incubation-program-for-ph-startups) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 6
- `sustainable` × 2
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
