# Word Count Report: https://www.liontcr.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 10,498
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Sources cited (pages crawled)

1. [https://liontcr.com/](https://liontcr.com/) — `en`, 434 tokens, 0 env hits
2. [https://liontcr.com/company](https://liontcr.com/company) — `en`, 902 tokens, 1 env hits — keywords: `environmental`×1
3. [https://liontcr.com/technology](https://liontcr.com/technology) — `en`, 461 tokens, 0 env hits
4. [https://liontcr.com/en-blog-posts/lion-tcr-announces-poster-presentation-of-phase-1-study-for-lead-product-liocyx-m-at-aasld-the-liver-meeting-2022](https://liontcr.com/en-blog-posts/lion-tcr-announces-poster-presentation-of-phase-1-study-for-lead-product-liocyx-m-at-aasld-the-liver-meeting-2022) — `en`, 981 tokens, 0 env hits
5. [https://liontcr.com/en-blog-posts/hsa-approval-for-clinical-trial-for-lion-tcrs-lead-product-liocyx-m-to-characterize-changes-in-liver-cancer-tumor-microenvironment](https://liontcr.com/en-blog-posts/hsa-approval-for-clinical-trial-for-lion-tcrs-lead-product-liocyx-m-to-characterize-changes-in-liver-cancer-tumor-microenvironment) — `en`, 1,172 tokens, 0 env hits
6. [https://liontcr.com/en-blog-posts/lion-tcr-secures-usd-40-million-series-b2-financing-revolutionizing-solid-tumor-treatment-with-mrna-encoding-tcr-t-cell-therapy](https://liontcr.com/en-blog-posts/lion-tcr-secures-usd-40-million-series-b2-financing-revolutionizing-solid-tumor-treatment-with-mrna-encoding-tcr-t-cell-therapy) — `en`, 1,647 tokens, 0 env hits
7. [https://liontcr.com/pipeline](https://liontcr.com/pipeline) — `en`, 557 tokens, 0 env hits
8. [https://liontcr.com/zh/home](https://liontcr.com/zh/home) — `mixed`, 101 tokens, 0 env hits
9. [https://liontcr.com/resources](https://liontcr.com/resources) — `en`, 422 tokens, 0 env hits
10. [https://liontcr.com/en-blog-posts/lion-tcr-secures-china-nmpa-ind-approval-for-gzl-016-an-innovative-mrna-based-tcr-t-cell-therapy-for-hepatocellular-carcinoma](https://liontcr.com/en-blog-posts/lion-tcr-secures-china-nmpa-ind-approval-for-gzl-016-an-innovative-mrna-based-tcr-t-cell-therapy-for-hepatocellular-carcinoma) — `en`, 1,398 tokens, 0 env hits
11. [https://liontcr.com/en-blog-posts/lion-tcr-clinched-the-outstanding-innovative-award](https://liontcr.com/en-blog-posts/lion-tcr-clinched-the-outstanding-innovative-award) — `en`, 1,335 tokens, 0 env hits
12. [https://liontcr.com/patients](https://liontcr.com/patients) — `en`, 334 tokens, 0 env hits
13. [https://liontcr.com/zh/company](https://liontcr.com/zh/company) — `zh-cn`, 104 tokens, 0 env hits
14. [https://liontcr.com/zh/technology](https://liontcr.com/zh/technology) — `en`, 177 tokens, 0 env hits
15. [https://liontcr.com/technology?235dc499_page=2](https://liontcr.com/technology?235dc499_page=2) — `en`, 473 tokens, 0 env hits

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
