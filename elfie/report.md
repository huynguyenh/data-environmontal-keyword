# Word Count Report: https://www.elfie.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, pt, vi, tr, fr, es, ar, ja, ko, de, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,107
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://www.elfie.co](https://www.elfie.co)
- `pt` → [https://pt-br.elfie.co](https://pt-br.elfie.co)
- `vi` → [https://vi.elfie.co](https://vi.elfie.co)
- `tr` → [https://tr.elfie.co](https://tr.elfie.co)
- `fr` → [https://fr.elfie.co](https://fr.elfie.co)
- `es` → [https://es.elfie.co](https://es.elfie.co)
- `ar` → [https://ar.elfie.co](https://ar.elfie.co)
- `ja` → [https://ja.elfie.co](https://ja.elfie.co)
- `ko` → [https://ko.elfie.co](https://ko.elfie.co)
- `de` → [https://de.elfie.co](https://de.elfie.co)
- `zh` → [https://zh-tw.elfie.co](https://zh-tw.elfie.co)

## Sources cited (pages crawled)

1. [https://elfie.co/](https://elfie.co/) — `en`, 496 tokens, 0 env hits
2. [https://elfie.co/ethics](https://elfie.co/ethics) — `en`, 342 tokens, 0 env hits
3. [https://elfie.co/about-us](https://elfie.co/about-us) — `en`, 1,071 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://elfie.co/articles](https://elfie.co/articles) — `en`, 112 tokens, 0 env hits
5. [https://elfie.co/healthcare](https://elfie.co/healthcare) — `en`, 211 tokens, 0 env hits
6. [https://elfie.co/everybody](https://elfie.co/everybody) — `en`, 354 tokens, 0 env hits
7. [https://elfie.co/ambassadors](https://elfie.co/ambassadors) — `en`, 404 tokens, 0 env hits
8. [https://elfie.co/employers](https://elfie.co/employers) — `en`, 214 tokens, 0 env hits
9. [https://elfie.co/care](https://elfie.co/care) — `en`, 487 tokens, 0 env hits
10. [https://elfie.co/chronic-diseases](https://elfie.co/chronic-diseases) — `en`, 407 tokens, 0 env hits
11. [https://elfie.co/pharma](https://elfie.co/pharma) — `en`, 336 tokens, 0 env hits
12. [https://elfie.co/knowledge/our-cookie-policy](https://elfie.co/knowledge/our-cookie-policy) — `en`, 553 tokens, 0 env hits
13. [https://elfie.co/digital-health](https://elfie.co/digital-health) — `en`, 509 tokens, 0 env hits
14. [https://elfie.co/insurers](https://elfie.co/insurers) — `en`, 446 tokens, 0 env hits
15. [https://elfie.co/product/medical](https://elfie.co/product/medical) — `en`, 165 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
