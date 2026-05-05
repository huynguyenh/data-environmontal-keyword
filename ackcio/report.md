# Word Count Report: https://www.ackcio.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,279
- **env_word_count:** 88
- **env_orientation_raw:** 1.06%

## Multi-language alternates declared by site

- `en` → [https://ackcio.com/](https://ackcio.com/)

## Sources cited (pages crawled)

1. [https://ackcio.com/](https://ackcio.com/) — `en`, 556 tokens, 0 env hits
2. [https://ackcio.com/company/about-us](https://ackcio.com/company/about-us) — `en`, 651 tokens, 3 env hits — keywords: `environments`×1, `carbon`×1, `climate`×1
3. [https://ackcio.com/reliable-data-collection-in-challenging-underground-environments-with-ackcio-beam](https://ackcio.com/reliable-data-collection-in-challenging-underground-environments-with-ackcio-beam) — `en`, 718 tokens, 9 env hits — keywords: `environments`×7, `environment`×2
4. [https://ackcio.com/environmental-social-and-governance-benefits-of-automated-monitoring](https://ackcio.com/environmental-social-and-governance-benefits-of-automated-monitoring) — `en`, 1,111 tokens, 26 env hits — keywords: `environmental`×6, `environment`×5, `sustainability`×3, `carbon`×2, `emissions`×2, `natural`×1, `solar`×1, `air`×1, `preserve`×1, `water`×1, `environments`×1, `preservation`×1, `preserved`×1
5. [https://ackcio.com/products/nodes/tiltmeter-lora](https://ackcio.com/products/nodes/tiltmeter-lora) — `en`, 252 tokens, 1 env hits — keywords: `environmental`×1
6. [https://ackcio.com/products/nodes/analogue](https://ackcio.com/products/nodes/analogue) — `en`, 210 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
7. [https://ackcio.com/industries/construction](https://ackcio.com/industries/construction) — `en`, 1,036 tokens, 8 env hits — keywords: `environments`×3, `water`×3, `environmental`×2
8. [https://ackcio.com/products/mesh](https://ackcio.com/products/mesh) — `en`, 537 tokens, 4 env hits — keywords: `environments`×3, `environmental`×1
9. [https://ackcio.com/products/nodes](https://ackcio.com/products/nodes) — `en`, 212 tokens, 2 env hits — keywords: `environments`×2
10. [https://ackcio.com/company/investors](https://ackcio.com/company/investors) — `en`, 71 tokens, 0 env hits
11. [https://ackcio.com/products/ackcio-accessories/battery-pack](https://ackcio.com/products/ackcio-accessories/battery-pack) — `en`, 124 tokens, 0 env hits
12. [https://ackcio.com/industries](https://ackcio.com/industries) — `en`, 181 tokens, 3 env hits — keywords: `environmental`×2, `environments`×1
13. [https://ackcio.com/products/nodes/digital](https://ackcio.com/products/nodes/digital) — `en`, 212 tokens, 3 env hits — keywords: `environments`×1, `environmental`×1, `water`×1
14. [https://ackcio.com/industries/mining](https://ackcio.com/industries/mining) — `en`, 1,768 tokens, 25 env hits — keywords: `water`×15, `environments`×5, `environmental`×4, `environment`×1
15. [https://ackcio.com/products](https://ackcio.com/products) — `en`, 640 tokens, 2 env hits — keywords: `environments`×1, `water`×1

## Env-word breakdown (matched, in original language)

- `environments` × 26
- `water` × 21
- `environmental` × 18
- `environment` × 8
- `carbon` × 3
- `sustainability` × 3
- `emissions` × 2
- `climate` × 1
- `natural` × 1
- `solar` × 1
- `air` × 1
- `preserve` × 1
- `preservation` × 1
- `preserved` × 1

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
