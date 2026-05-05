# Word Count Report: https://www.globiscapital.co.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 5,405
- **env_word_count:** 6
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `ja` → [https://globiscapital.co.jp/en](https://globiscapital.co.jp/en)

## Sources cited (pages crawled)

1. [https://globiscapital.co.jp/en](https://globiscapital.co.jp/en) — `en`, 449 tokens, 0 env hits
2. [https://globiscapital.co.jp/en/about/history](https://globiscapital.co.jp/en/about/history) — `en`, 3,578 tokens, 6 env hits — keywords: `environment`×3, `sustainability`×2, `waste`×1
3. [https://globiscapital.co.jp/en/about/value](https://globiscapital.co.jp/en/about/value) — `en`, 467 tokens, 0 env hits
4. [https://globiscapital.co.jp/en/companies/visional](https://globiscapital.co.jp/en/companies/visional) — `en`, 87 tokens, 0 env hits
5. [https://globiscapital.co.jp/en/company](https://globiscapital.co.jp/en/company) — `en`, 78 tokens, 0 env hits
6. [https://globiscapital.co.jp/en/companies/acompany](https://globiscapital.co.jp/en/companies/acompany) — `en`, 65 tokens, 0 env hits
7. [https://globiscapital.co.jp/en/companies/smartnews](https://globiscapital.co.jp/en/companies/smartnews) — `en`, 66 tokens, 0 env hits
8. [https://globiscapital.co.jp/en/team](https://globiscapital.co.jp/en/team) — `en`, 78 tokens, 0 env hits
9. [https://globiscapital.co.jp/en/companies/gree](https://globiscapital.co.jp/en/companies/gree) — `en`, 87 tokens, 0 env hits
10. [https://globiscapital.co.jp/en/companies/kakehashi](https://globiscapital.co.jp/en/companies/kakehashi) — `en`, 82 tokens, 0 env hits
11. [https://globiscapital.co.jp/en/companies/mercari](https://globiscapital.co.jp/en/companies/mercari) — `en`, 93 tokens, 0 env hits
12. [https://globiscapital.co.jp/en/companies/ifactory](https://globiscapital.co.jp/en/companies/ifactory) — `en`, 75 tokens, 0 env hits
13. [https://globiscapital.co.jp/en/companies/telexistence](https://globiscapital.co.jp/en/companies/telexistence) — `en`, 74 tokens, 0 env hits
14. [https://globiscapital.co.jp/en/companies/andpad](https://globiscapital.co.jp/en/companies/andpad) — `en`, 75 tokens, 0 env hits
15. [https://globiscapital.co.jp/en/companies/hakkiafrica](https://globiscapital.co.jp/en/companies/hakkiafrica) — `en`, 51 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `sustainability` × 2
- `waste` × 1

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
