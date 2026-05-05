# Word Count Report: https://www.govincapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,668
- **env_word_count:** 5
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://govincapital.com/](https://govincapital.com/)

## Sources cited (pages crawled)

1. [https://govincapital.com/](https://govincapital.com/) — `en`, 223 tokens, 0 env hits
2. [https://govincapital.com/index.php](https://govincapital.com/index.php) — `en`, 223 tokens, 0 env hits
3. [https://govincapital.com/mentor-form](https://govincapital.com/mentor-form) — `en`, 38 tokens, 0 env hits
4. [https://govincapital.com/mentor-form.php](https://govincapital.com/mentor-form.php) — `en`, 38 tokens, 0 env hits
5. [https://govincapital.com/edtech.php](https://govincapital.com/edtech.php) — `en`, 84 tokens, 0 env hits
6. [https://govincapital.com/acktek.php](https://govincapital.com/acktek.php) — `en`, 432 tokens, 2 env hits — keywords: `environment`×2
7. [https://govincapital.com/govin-team.php](https://govincapital.com/govin-team.php) — `en`, 248 tokens, 0 env hits
8. [https://govincapital.com/ebeecare.php](https://govincapital.com/ebeecare.php) — `en`, 332 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://govincapital.com/investment.php](https://govincapital.com/investment.php) — `en`, 19 tokens, 0 env hits
10. [https://govincapital.com/apply.php](https://govincapital.com/apply.php) — `en`, 49 tokens, 0 env hits
11. [https://govincapital.com/greenline.php](https://govincapital.com/greenline.php) — `en`, 562 tokens, 1 env hits — keywords: `wasted`×1
12. [https://govincapital.com/aktivo.php](https://govincapital.com/aktivo.php) — `en`, 184 tokens, 0 env hits
13. [https://govincapital.com/apply](https://govincapital.com/apply) — `en`, 49 tokens, 0 env hits
14. [https://govincapital.com/care.php](https://govincapital.com/care.php) — `en`, 305 tokens, 0 env hits
15. [https://govincapital.com/media.php](https://govincapital.com/media.php) — `en`, 882 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `sustainable` × 1
- `wasted` × 1
- `sustainability` × 1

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
