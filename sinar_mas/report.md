# Word Count Report: https://www.sinarmas.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 6,662
- **env_word_count:** 5
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `id` → [https://sinarmas.com/](https://sinarmas.com/)

## Sources cited (pages crawled)

1. [https://sinarmas.com/](https://sinarmas.com/) — `id`, 338 tokens, 0 env hits
2. [https://sinarmas.com/sustainability.html](https://sinarmas.com/sustainability.html) — `id`, 288 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://sinarmas.com/communication-and-technology.html](https://sinarmas.com/communication-and-technology.html) — `id`, 187 tokens, 0 env hits
4. [https://sinarmas.com/financial-services.html](https://sinarmas.com/financial-services.html) — `id`, 148 tokens, 0 env hits
5. [https://sinarmas.com/agribusiness-and-food.html](https://sinarmas.com/agribusiness-and-food.html) — `id`, 232 tokens, 0 env hits
6. [https://sinarmas.com/blog?p=4343](https://sinarmas.com/blog?p=4343) — `id`, 889 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://sinarmas.com/6values](https://sinarmas.com/6values) — `ca`, 2 tokens, 0 env hits
8. [https://sinarmas.com/wartapers?p=782](https://sinarmas.com/wartapers?p=782) — `id`, 847 tokens, 0 env hits
9. [https://sinarmas.com/wartapers/index.php/about](https://sinarmas.com/wartapers/index.php/about) — `id`, 252 tokens, 0 env hits
10. [https://sinarmas.com/smilemagazine/index.php/2020/09/10/kampus-sekolah-vokasi-undip-virtual-peresmiannya-nyata-dukungannya](https://sinarmas.com/smilemagazine/index.php/2020/09/10/kampus-sekolah-vokasi-undip-virtual-peresmiannya-nyata-dukungannya) — `id`, 1,170 tokens, 1 env hits — keywords: `air`×1
11. [https://sinarmas.com/smilemagazine/index.php/about-us](https://sinarmas.com/smilemagazine/index.php/about-us) — `id`, 232 tokens, 1 env hits — keywords: `air`×1
12. [https://sinarmas.com/energy-and-infrastructure.html](https://sinarmas.com/energy-and-infrastructure.html) — `id`, 152 tokens, 0 env hits
13. [https://sinarmas.com/blog?p=4332](https://sinarmas.com/blog?p=4332) — `id`, 1,000 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://sinarmas.com/initiativeproject.html](https://sinarmas.com/initiativeproject.html) — `id`, 344 tokens, 0 env hits
15. [https://sinarmas.com/tnc.html](https://sinarmas.com/tnc.html) — `id`, 581 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `air` × 2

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
