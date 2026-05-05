# Word Count Report: https://www.binar.co.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 22,337
- **env_word_count:** 28
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `id` → [https://binar.co.id/](https://binar.co.id/)

## Sources cited (pages crawled)

1. [https://binar.co.id/](https://binar.co.id/) — `en`, 1,553 tokens, 3 env hits — keywords: `sustainable`×3
2. [https://binar.co.id/id/about](https://binar.co.id/id/about) — `?`, 0 tokens, 0 env hits
3. [https://binar.co.id/case/telco/indosat-x-binar-turning-local-activation-into-strategic-business-impact](https://binar.co.id/case/telco/indosat-x-binar-turning-local-activation-into-strategic-business-impact) — `mixed`, 1,487 tokens, 2 env hits — keywords: `sustainable`×2
4. [https://binar.co.id/about](https://binar.co.id/about) — `en`, 1,584 tokens, 2 env hits — keywords: `sustainable`×2
5. [https://binar.co.id/case/government/ai-garuda-impact-summir-regional-1-banten-jadi-provinsi-pertama-yang-bawa-terobosan-ai-daerah-ke-panggung-nasional](https://binar.co.id/case/government/ai-garuda-impact-summir-regional-1-banten-jadi-provinsi-pertama-yang-bawa-terobosan-ai-daerah-ke-panggung-nasional) — `id`, 1,975 tokens, 2 env hits — keywords: `sustainable`×2
6. [https://binar.co.id/service/capacity-building](https://binar.co.id/service/capacity-building) — `en`, 3,164 tokens, 3 env hits — keywords: `sustainable`×3
7. [https://binar.co.id/service](https://binar.co.id/service) — `id`, 1,703 tokens, 0 env hits
8. [https://binar.co.id/service/tech-consulting](https://binar.co.id/service/tech-consulting) — `en`, 1,593 tokens, 2 env hits — keywords: `sustainable`×2
9. [https://binar.co.id/service/rekrut-talenta-digital](https://binar.co.id/service/rekrut-talenta-digital) — `en`, 2,031 tokens, 2 env hits — keywords: `sustainable`×2
10. [https://binar.co.id/service/tech-talent-solution](https://binar.co.id/service/tech-talent-solution) — `en`, 2,031 tokens, 2 env hits — keywords: `sustainable`×2
11. [https://binar.co.id/case/manufacture/toyota-x-binar-ui-ux-design-mindset-training](https://binar.co.id/case/manufacture/toyota-x-binar-ui-ux-design-mindset-training) — `en`, 2,102 tokens, 2 env hits — keywords: `sustainable`×2
12. [https://binar.co.id/case/manufacture](https://binar.co.id/case/manufacture) — `en`, 701 tokens, 2 env hits — keywords: `sustainable`×2
13. [https://binar.co.id/case/government/145000-asn-indonesia-bertansformasi-digital-melalui-microsoft-elevate-bersama-binar-dan-bkn](https://binar.co.id/case/government/145000-asn-indonesia-bertansformasi-digital-melalui-microsoft-elevate-bersama-binar-dan-bkn) — `en`, 1,452 tokens, 2 env hits — keywords: `sustainable`×2
14. [https://binar.co.id/case/education](https://binar.co.id/case/education) — `en`, 486 tokens, 2 env hits — keywords: `sustainable`×2
15. [https://binar.co.id/case/fmcg](https://binar.co.id/case/fmcg) — `en`, 475 tokens, 2 env hits — keywords: `sustainable`×2

## Env-word breakdown (matched, in original language)

- `sustainable` × 28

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
