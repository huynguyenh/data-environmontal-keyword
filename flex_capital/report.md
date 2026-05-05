# Word Count Report: https://www.flexcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,563
- **env_word_count:** 5
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://flexcapital.com/](https://flexcapital.com/)

## Sources cited (pages crawled)

1. [https://flexcapital.com/](https://flexcapital.com/) — `en`, 319 tokens, 0 env hits
2. [https://flexcapital.com/portfolio-companies](https://flexcapital.com/portfolio-companies) — `en`, 139 tokens, 0 env hits
3. [https://flexcapital.com/journal](https://flexcapital.com/journal) — `en`, 1,024 tokens, 0 env hits
4. [https://flexcapital.com/post/gokul-rajaram-on-building-ad-platforms-ais-impact-and-the-venture-transition](https://flexcapital.com/post/gokul-rajaram-on-building-ad-platforms-ais-impact-and-the-venture-transition) — `en`, 287 tokens, 0 env hits
5. [https://flexcapital.com/post/investors-dont-actually-care-about-stock-based-compensation](https://flexcapital.com/post/investors-dont-actually-care-about-stock-based-compensation) — `en`, 1,008 tokens, 0 env hits
6. [https://flexcapital.com/post/data-as-a-service-bible-everything-you-wanted-to-know-about-running-daas-companies](https://flexcapital.com/post/data-as-a-service-bible-everything-you-wanted-to-know-about-running-daas-companies) — `en`, 8,141 tokens, 4 env hits — keywords: `watermarks`×2, `watermarking`×1, `preserve`×1
7. [https://flexcapital.com/lps](https://flexcapital.com/lps) — `en`, 391 tokens, 0 env hits
8. [https://flexcapital.com/our-team](https://flexcapital.com/our-team) — `en`, 1,179 tokens, 0 env hits
9. [https://flexcapital.com/post/beehiiv-ceo-tyler-denk-on-why-email-still-beats-every-social-platform](https://flexcapital.com/post/beehiiv-ceo-tyler-denk-on-why-email-still-beats-every-social-platform) — `en`, 292 tokens, 0 env hits
10. [https://flexcapital.com/post/mark-pincus-on-product-frameworks-platform-risk-and-public-market-investing](https://flexcapital.com/post/mark-pincus-on-product-frameworks-platform-risk-and-public-market-investing) — `en`, 299 tokens, 0 env hits
11. [https://flexcapital.com/post/trust-technology-and-the-future-of-family-safety-life360-ceo-chris-hulls](https://flexcapital.com/post/trust-technology-and-the-future-of-family-safety-life360-ceo-chris-hulls) — `en`, 290 tokens, 0 env hits
12. [https://flexcapital.com/portfolio-companies?b81aee3f_page=2](https://flexcapital.com/portfolio-companies?b81aee3f_page=2) — `en`, 121 tokens, 0 env hits
13. [https://flexcapital.com/post/openai-cso-jason-kwon-the-real-bottlenecks-in-ai](https://flexcapital.com/post/openai-cso-jason-kwon-the-real-bottlenecks-in-ai) — `en`, 308 tokens, 0 env hits
14. [https://flexcapital.com/post/announcing-our-new-gp-paul-johnson](https://flexcapital.com/post/announcing-our-new-gp-paul-johnson) — `en`, 403 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://flexcapital.com/post/from-near-shutdown-to-40m-arr-in-five-months-eric-simons-on-building-bolt-new](https://flexcapital.com/post/from-near-shutdown-to-40m-arr-in-five-months-eric-simons-on-building-bolt-new) — `en`, 362 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `watermarks` × 2
- `watermarking` × 1
- `preserve` × 1
- `sustainable` × 1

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
