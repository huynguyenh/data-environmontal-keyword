# Word Count Report: https://www.fr8labs.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,038
- **env_word_count:** 20
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://fr8labs.co/](https://fr8labs.co/)

## Sources cited (pages crawled)

1. [https://fr8labs.co/](https://fr8labs.co/) — `en`, 2,067 tokens, 4 env hits — keywords: `air`×3, `natural`×1
2. [https://fr8labs.co/company/about](https://fr8labs.co/company/about) — `en`, 590 tokens, 0 env hits
3. [https://fr8labs.co/solutions/ai-companion](https://fr8labs.co/solutions/ai-companion) — `en`, 611 tokens, 1 env hits — keywords: `air`×1
4. [https://fr8labs.co/solutions/ecosystem-services](https://fr8labs.co/solutions/ecosystem-services) — `en`, 648 tokens, 1 env hits — keywords: `air`×1
5. [https://fr8labs.co/solutions/accounting](https://fr8labs.co/solutions/accounting) — `en`, 1,343 tokens, 1 env hits — keywords: `air`×1
6. [https://fr8labs.co/solutions/fms](https://fr8labs.co/solutions/fms) — `en`, 1,493 tokens, 8 env hits — keywords: `air`×8
7. [https://fr8labs.co/solutions/portals](https://fr8labs.co/solutions/portals) — `en`, 858 tokens, 0 env hits
8. [https://fr8labs.co/solutions/docusense](https://fr8labs.co/solutions/docusense) — `en`, 648 tokens, 0 env hits
9. [https://fr8labs.co/solutions/ai-analytics](https://fr8labs.co/solutions/ai-analytics) — `en`, 642 tokens, 3 env hits — keywords: `natural`×2, `air`×1
10. [https://fr8labs.co/solutions](https://fr8labs.co/solutions) — `en`, 342 tokens, 0 env hits
11. [https://fr8labs.co/solutions/notification-hub](https://fr8labs.co/solutions/notification-hub) — `en`, 828 tokens, 0 env hits
12. [https://fr8labs.co/solutions/ai-playbooks](https://fr8labs.co/solutions/ai-playbooks) — `en`, 927 tokens, 0 env hits
13. [https://fr8labs.co/solutions/community](https://fr8labs.co/solutions/community) — `en`, 389 tokens, 0 env hits
14. [https://fr8labs.co/solutions/crm](https://fr8labs.co/solutions/crm) — `en`, 1,274 tokens, 2 env hits — keywords: `air`×2
15. [https://fr8labs.co/who-we-serve/operations](https://fr8labs.co/who-we-serve/operations) — `en`, 378 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 17
- `natural` × 3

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
