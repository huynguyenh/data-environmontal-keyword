# Word Count Report: https://www.ariseventures.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,305
- **env_word_count:** 35
- **env_orientation_raw:** 0.81%

## Multi-language alternates declared by site

- `en` → [https://ariseventures.vc/](https://ariseventures.vc/)

## Sources cited (pages crawled)

1. [https://ariseventures.vc/](https://ariseventures.vc/) — `en`, 156 tokens, 0 env hits
2. [https://ariseventures.vc/impact](https://ariseventures.vc/impact) — `en`, 303 tokens, 7 env hits — keywords: `sustainable`×3, `energy`×1, `emissions`×1, `environmental`×1, `climate`×1
3. [https://ariseventures.vc/aboutus](https://ariseventures.vc/aboutus) — `en`, 787 tokens, 9 env hits — keywords: `climate`×4, `sustainable`×1, `waste`×1, `sustainability`×1, `energy`×1, `environment`×1
4. [https://ariseventures.vc/about-6](https://ariseventures.vc/about-6) — `en`, 832 tokens, 11 env hits — keywords: `climate`×5, `sustainability`×3, `environmental`×2, `sustainable`×1
5. [https://ariseventures.vc/gladful](https://ariseventures.vc/gladful) — `en`, 95 tokens, 1 env hits — keywords: `preservatives`×1
6. [https://ariseventures.vc/consure](https://ariseventures.vc/consure) — `en`, 69 tokens, 0 env hits
7. [https://ariseventures.vc/lovelocal](https://ariseventures.vc/lovelocal) — `en`, 80 tokens, 0 env hits
8. [https://ariseventures.vc/the-strongher-100](https://ariseventures.vc/the-strongher-100) — `en`, 293 tokens, 0 env hits
9. [https://ariseventures.vc/joules-to-watts](https://ariseventures.vc/joules-to-watts) — `en`, 68 tokens, 0 env hits
10. [https://ariseventures.vc/ankita-strongher](https://ariseventures.vc/ankita-strongher) — `en`, 582 tokens, 1 env hits — keywords: `energy`×1
11. [https://ariseventures.vc/luxola](https://ariseventures.vc/luxola) — `en`, 96 tokens, 0 env hits
12. [https://ariseventures.vc/arise-accelerator](https://ariseventures.vc/arise-accelerator) — `en`, 372 tokens, 5 env hits — keywords: `climate`×4, `sustainable`×1
13. [https://ariseventures.vc/copy-of-climate-change-innovators-cohort](https://ariseventures.vc/copy-of-climate-change-innovators-cohort) — `en`, 202 tokens, 0 env hits
14. [https://ariseventures.vc/kivuto](https://ariseventures.vc/kivuto) — `en`, 72 tokens, 0 env hits
15. [https://ariseventures.vc/copy-of-arise-connect-1](https://ariseventures.vc/copy-of-arise-connect-1) — `en`, 298 tokens, 1 env hits — keywords: `climate`×1

## Env-word breakdown (matched, in original language)

- `climate` × 15
- `sustainable` × 6
- `sustainability` × 4
- `energy` × 3
- `environmental` × 3
- `emissions` × 1
- `waste` × 1
- `environment` × 1
- `preservatives` × 1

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
