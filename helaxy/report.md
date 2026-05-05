# Word Count Report: https://www.helaxy.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 25
- **env_word_count:** 2
- **env_orientation_raw:** 8.00%

## Multi-language alternates declared by site

- `en` → [https://helaxy.com/](https://helaxy.com/)

## Sources cited (pages crawled)

1. [https://helaxy.com/](https://helaxy.com/) — `en`, 3 tokens, 0 env hits
2. [https://helaxy.com/products-environmental.php](https://helaxy.com/products-environmental.php) — `ca`, 1 tokens, 1 env hits — keywords: `environmental`×1
3. [https://helaxy.com/company-core-values.php](https://helaxy.com/company-core-values.php) — `ca`, 2 tokens, 0 env hits
4. [https://helaxy.com/products-environmental.php?lang=en](https://helaxy.com/products-environmental.php?lang=en) — `ca`, 1 tokens, 1 env hits — keywords: `environmental`×1
5. [https://helaxy.com/company-core-values.php?lang=en](https://helaxy.com/company-core-values.php?lang=en) — `ca`, 2 tokens, 0 env hits
6. [https://helaxy.com/products-oncology.php](https://helaxy.com/products-oncology.php) — `en`, 1 tokens, 0 env hits
7. [https://helaxy.com/services-application-notes.php](https://helaxy.com/services-application-notes.php) — `mixed`, 1 tokens, 0 env hits
8. [https://helaxy.com/company-business-terms.php](https://helaxy.com/company-business-terms.php) — `de`, 3 tokens, 0 env hits
9. [https://helaxy.com/company-press-releases.php](https://helaxy.com/company-press-releases.php) — `en`, 2 tokens, 0 env hits
10. [https://helaxy.com/products-genetics.php](https://helaxy.com/products-genetics.php) — `mixed`, 1 tokens, 0 env hits
11. [https://helaxy.com/products-ruo.php](https://helaxy.com/products-ruo.php) — `de`, 1 tokens, 0 env hits
12. [https://helaxy.com/company-scientific-partners.php](https://helaxy.com/company-scientific-partners.php) — `mixed`, 2 tokens, 0 env hits
13. [https://helaxy.com/products-microbiology.php](https://helaxy.com/products-microbiology.php) — `cy`, 1 tokens, 0 env hits
14. [https://helaxy.com/products-veterinary.php](https://helaxy.com/products-veterinary.php) — `mixed`, 1 tokens, 0 env hits
15. [https://helaxy.com/company-working-at-helaxy.php](https://helaxy.com/company-working-at-helaxy.php) — `en`, 3 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 2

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
