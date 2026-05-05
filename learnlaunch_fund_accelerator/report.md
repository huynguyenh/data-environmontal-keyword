# Word Count Report: https://www.learnlaunch.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,399
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://learnlaunch.com/](https://learnlaunch.com/)

## Sources cited (pages crawled)

1. [https://learnlaunch.com/](https://learnlaunch.com/) — `en`, 91 tokens, 0 env hits
2. [https://learnlaunch.com/5-myths-about-the-common-core](https://learnlaunch.com/5-myths-about-the-common-core) — `en`, 607 tokens, 0 env hits
3. [https://learnlaunch.com/10-qas-about-edx-and-open-edx](https://learnlaunch.com/10-qas-about-edx-and-open-edx) — `en`, 925 tokens, 0 env hits
4. [https://learnlaunch.com/thinking-about-applying-to-the-learnlaunch-accelerator-you-should-heres-why](https://learnlaunch.com/thinking-about-applying-to-the-learnlaunch-accelerator-you-should-heres-why) — `en`, 598 tokens, 0 env hits
5. [https://learnlaunch.com/learnlaunch-fund-accelerator-named-a-2026-emerging-impact-manager-by-impactassets-50](https://learnlaunch.com/learnlaunch-fund-accelerator-named-a-2026-emerging-impact-manager-by-impactassets-50) — `en`, 468 tokens, 1 env hits — keywords: `environmental`×1
6. [https://learnlaunch.com/about-campus](https://learnlaunch.com/about-campus) — `?`, 0 tokens, 0 env hits
7. [https://learnlaunch.com/impact](https://learnlaunch.com/impact) — `en`, 269 tokens, 0 env hits
8. [https://learnlaunch.com/5-myths-about-the-common-core/670xnximg-phpqsrchblog-learnlaunch-org_wp-content_uploads_2014_05_284_article_commoncore_0-1024x451-jpgaw670ah-pagespeed-ic-jlsp5dhjmo](https://learnlaunch.com/5-myths-about-the-common-core/670xnximg-phpqsrchblog-learnlaunch-org_wp-content_uploads_2014_05_284_article_commoncore_0-1024x451-jpgaw670ah-pagespeed-ic-jlsp5dhjmo) — `en`, 30 tokens, 0 env hits
9. [https://learnlaunch.com/10-qas-about-edx-and-open-edx/a433e923-4015-4534-a641-0bf5276c0e04](https://learnlaunch.com/10-qas-about-edx-and-open-edx/a433e923-4015-4534-a641-0bf5276c0e04) — `en`, 12 tokens, 0 env hits
10. [https://learnlaunch.com/meet-unruly-studios-join-kickstarter-campaign/learn-more-about-1](https://learnlaunch.com/meet-unruly-studios-join-kickstarter-campaign/learn-more-about-1) — `en`, 35 tokens, 0 env hits
11. [https://learnlaunch.com/impact/page/2?et_blog](https://learnlaunch.com/impact/page/2?et_blog) — `en`, 258 tokens, 0 env hits
12. [https://learnlaunch.com/impact/page/3?et_blog](https://learnlaunch.com/impact/page/3?et_blog) — `en`, 272 tokens, 0 env hits
13. [https://learnlaunch.com/impact?et_blog](https://learnlaunch.com/impact?et_blog) — `en`, 269 tokens, 0 env hits
14. [https://learnlaunch.com/impact/page/4?et_blog](https://learnlaunch.com/impact/page/4?et_blog) — `en`, 289 tokens, 0 env hits
15. [https://learnlaunch.com/impact/page/5?et_blog](https://learnlaunch.com/impact/page/5?et_blog) — `en`, 276 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 1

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
