# Word Count Report: https://www.jungle.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 20,079
- **env_word_count:** 65
- **env_orientation_raw:** 0.32%

## Sources cited (pages crawled)

1. [https://jungle.vc/](https://jungle.vc/) — `en`, 315 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://jungle.vc/resources/pratilipis-mission-to-become-bharats-biggest-storyteller](https://jungle.vc/resources/pratilipis-mission-to-become-bharats-biggest-storyteller) — `en`, 1,617 tokens, 5 env hits — keywords: `waterfield`×2, `environment`×1, `natural`×1, `climate`×1
3. [https://jungle.vc/bud](https://jungle.vc/bud) — `?`, 0 tokens, 0 env hits
4. [https://jungle.vc/team](https://jungle.vc/team) — `en`, 580 tokens, 0 env hits
5. [https://jungle.vc/first-cheque](https://jungle.vc/first-cheque) — `en`, 829 tokens, 0 env hits
6. [https://jungle.vc/climate-strategy](https://jungle.vc/climate-strategy) — `en`, 350 tokens, 20 env hits — keywords: `climate`×17, `emissions`×2, `environments`×1
7. [https://jungle.vc/resources](https://jungle.vc/resources) — `en`, 2,376 tokens, 6 env hits — keywords: `waterfield`×4, `climate`×2
8. [https://jungle.vc/portfolio](https://jungle.vc/portfolio) — `en`, 6,590 tokens, 12 env hits — keywords: `climate`×4, `waterfield`×2, `sustainable`×2, `preserve`×1, `waterfieldadvisors`×1, `environment`×1, `carbon`×1
9. [https://jungle.vc/grievance-redressal](https://jungle.vc/grievance-redressal) — `en`, 156 tokens, 1 env hits — keywords: `environmental`×1
10. [https://jungle.vc/resources/how-drift-transformed-from-product-led-growth-to-enterprise-sales](https://jungle.vc/resources/how-drift-transformed-from-product-led-growth-to-enterprise-sales) — `en`, 2,438 tokens, 4 env hits — keywords: `waterfield`×2, `sustainability`×1, `climate`×1
11. [https://jungle.vc/resources/infinity-fincorp-solutions-secures-26m-led-by-jungle-ventures](https://jungle.vc/resources/infinity-fincorp-solutions-secures-26m-led-by-jungle-ventures) — `en`, 887 tokens, 3 env hits — keywords: `waterfield`×2, `climate`×1
12. [https://jungle.vc/resources/jungle-backs-agritech-company-kisaansay-with-2m-pre-seed-via-first-cheque-jungle](https://jungle.vc/resources/jungle-backs-agritech-company-kisaansay-with-2m-pre-seed-via-first-cheque-jungle) — `en`, 895 tokens, 3 env hits — keywords: `waterfield`×2, `climate`×1
13. [https://jungle.vc/resources/the-quantum-leap-in-mobility-technology-that-evs-represent](https://jungle.vc/resources/the-quantum-leap-in-mobility-technology-that-evs-represent) — `en`, 1,468 tokens, 7 env hits — keywords: `waterfield`×2, `environmental`×1, `air`×1, `carbon`×1, `emissions`×1, `climate`×1
14. [https://jungle.vc/resources/how-evermos-is-building-the-largest-social-commerce-company-in-indonesia](https://jungle.vc/resources/how-evermos-is-building-the-largest-social-commerce-company-in-indonesia) — `en`, 1,571 tokens, 3 env hits — keywords: `waterfield`×2, `climate`×1
15. [https://jungle.vc/search](https://jungle.vc/search) — `en`, 7 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 29
- `waterfield` × 18
- `sustainable` × 3
- `emissions` × 3
- `environment` × 2
- `carbon` × 2
- `environmental` × 2
- `natural` × 1
- `environments` × 1
- `preserve` × 1
- `waterfieldadvisors` × 1
- `sustainability` × 1
- `air` × 1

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
