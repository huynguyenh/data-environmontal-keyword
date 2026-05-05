# Word Count Report: https://www.angelcentral.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,444
- **env_word_count:** 17
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://angelcentral.co/](https://angelcentral.co/)

## Sources cited (pages crawled)

1. [https://angelcentral.co/](https://angelcentral.co/) — `en`, 317 tokens, 0 env hits
2. [https://angelcentral.co/about](https://angelcentral.co/about) — `en`, 519 tokens, 0 env hits
3. [https://angelcentral.co/startups/startup-faqs](https://angelcentral.co/startups/startup-faqs) — `en`, 1,013 tokens, 0 env hits
4. [https://angelcentral.co/events/workshops](https://angelcentral.co/events/workshops) — `en`, 291 tokens, 0 env hits
5. [https://angelcentral.co/investors/membership](https://angelcentral.co/investors/membership) — `en`, 1,488 tokens, 1 env hits — keywords: `natural`×1
6. [https://angelcentral.co/sign-up/startup](https://angelcentral.co/sign-up/startup) — `en`, 42 tokens, 0 env hits
7. [https://angelcentral.co/syndicate](https://angelcentral.co/syndicate) — `en`, 1,570 tokens, 8 env hits — keywords: `air`×2, `landscaping`×1, `natural`×1, `energy`×1, `environmental`×1, `recycles`×1, `waste`×1
8. [https://angelcentral.co/introduction-to-angel-investing](https://angelcentral.co/introduction-to-angel-investing) — `en`, 854 tokens, 3 env hits — keywords: `natural`×2, `energy`×1
9. [https://angelcentral.co/investors/investor-faqs](https://angelcentral.co/investors/investor-faqs) — `en`, 2,380 tokens, 0 env hits
10. [https://angelcentral.co/startups/raise-with-us](https://angelcentral.co/startups/raise-with-us) — `en`, 1,779 tokens, 1 env hits — keywords: `environment`×1
11. [https://angelcentral.co/investors/arc](https://angelcentral.co/investors/arc) — `en`, 688 tokens, 0 env hits
12. [https://angelcentral.co/angel-investing](https://angelcentral.co/angel-investing) — `en`, 651 tokens, 0 env hits
13. [https://angelcentral.co/events/pitch-days](https://angelcentral.co/events/pitch-days) — `en`, 185 tokens, 0 env hits
14. [https://angelcentral.co/events/networking/5LRNEMFGDXMOGM3/coffee-chat-with-angelcentral](https://angelcentral.co/events/networking/5LRNEMFGDXMOGM3/coffee-chat-with-angelcentral) — `en`, 106 tokens, 0 env hits
15. [https://angelcentral.co/events/past-workshops](https://angelcentral.co/events/past-workshops) — `en`, 2,561 tokens, 4 env hits — keywords: `climate`×2, `environment`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `air` × 2
- `energy` × 2
- `environment` × 2
- `climate` × 2
- `landscaping` × 1
- `environmental` × 1
- `recycles` × 1
- `waste` × 1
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
