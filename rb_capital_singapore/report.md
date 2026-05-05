# Word Count Report: https://www.rbcapital.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,887
- **env_word_count:** 1
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://rbcapital.com.sg/](https://rbcapital.com.sg/)

## Sources cited (pages crawled)

1. [https://rbcapital.com.sg/](https://rbcapital.com.sg/) — `en`, 335 tokens, 0 env hits
2. [https://rbcapital.com.sg/about-us](https://rbcapital.com.sg/about-us) — `en`, 335 tokens, 0 env hits
3. [https://rbcapital.com.sg/gallery](https://rbcapital.com.sg/gallery) — `en`, 25 tokens, 0 env hits
4. [https://rbcapital.com.sg/intercontinental-singapore-robertson-quay](https://rbcapital.com.sg/intercontinental-singapore-robertson-quay) — `en`, 11 tokens, 0 env hits
5. [https://rbcapital.com.sg/efg-gallery](https://rbcapital.com.sg/efg-gallery) — `mixed`, 15 tokens, 0 env hits
6. [https://rbcapital.com.sg/hospitality-old](https://rbcapital.com.sg/hospitality-old) — `en`, 324 tokens, 0 env hits
7. [https://rbcapital.com.sg/retail](https://rbcapital.com.sg/retail) — `en`, 371 tokens, 1 env hits — keywords: `waterfront`×1
8. [https://rbcapital.com.sg/office-1](https://rbcapital.com.sg/office-1) — `en`, 303 tokens, 0 env hits
9. [https://rbcapital.com.sg/holidayinnexpressclarkequay-gallery](https://rbcapital.com.sg/holidayinnexpressclarkequay-gallery) — `en`, 32 tokens, 0 env hits
10. [https://rbcapital.com.sg/commercial-retail](https://rbcapital.com.sg/commercial-retail) — `en`, 11 tokens, 0 env hits
11. [https://rbcapital.com.sg/cuppageterrace-gallery](https://rbcapital.com.sg/cuppageterrace-gallery) — `en`, 25 tokens, 0 env hits
12. [https://rbcapital.com.sg/gallery?itemId=96e5yn76jpzhmpff66ffkt764t9una-maccc](https://rbcapital.com.sg/gallery?itemId=96e5yn76jpzhmpff66ffkt764t9una-maccc) — `en`, 25 tokens, 0 env hits
13. [https://rbcapital.com.sg/gallery?itemId=cpl64yh7lby6aa28ui3ccnn1isxhju-fabb6](https://rbcapital.com.sg/gallery?itemId=cpl64yh7lby6aa28ui3ccnn1isxhju-fabb6) — `en`, 25 tokens, 0 env hits
14. [https://rbcapital.com.sg/gallery?itemId=mdfzc5mo37jdpk7yo4goaw5tmpb16m-ll5z5](https://rbcapital.com.sg/gallery?itemId=mdfzc5mo37jdpk7yo4goaw5tmpb16m-ll5z5) — `en`, 25 tokens, 0 env hits
15. [https://rbcapital.com.sg/gallery?itemId=3gzfj7cbjlqkxcd0igwkt9qn6ri1mo-sz2z9](https://rbcapital.com.sg/gallery?itemId=3gzfj7cbjlqkxcd0igwkt9qn6ri1mo-sz2z9) — `en`, 25 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterfront` × 1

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
