# Word Count Report: https://www.kasikornvision.com/en/home

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** th (primary: `th`)
- **translated:** 0
- **total_word_count:** 9,399
- **env_word_count:** 9
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `th` → [https://kasikornvision.com/en/home](https://kasikornvision.com/en/home)

## Sources cited (pages crawled)

1. [https://kasikornvision.com/en/home](https://kasikornvision.com/en/home) — `en`, 671 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://kasikornvision.com/en/insight/KBank-invests-8-billion-Baht.html](https://kasikornvision.com/en/insight/KBank-invests-8-billion-Baht.html) — `en`, 842 tokens, 1 env hits — keywords: `environment`×1
3. [https://kasikornvision.com/en/insight/Beacon’s investment in Vui App.html](https://kasikornvision.com/en/insight/Beacon’s investment in Vui App.html) — `en`, 969 tokens, 2 env hits — keywords: `water`×2
4. [https://kasikornvision.com/en/insight/Kbank-and-LINE-Join-Force-to-Establish.html](https://kasikornvision.com/en/insight/Kbank-and-LINE-Join-Force-to-Establish.html) — `en`, 690 tokens, 0 env hits
5. [https://kasikornvision.com/en/insight](https://kasikornvision.com/en/insight) — `en`, 252 tokens, 0 env hits
6. [https://kasikornvision.com/id/home](https://kasikornvision.com/id/home) — `mixed`, 560 tokens, 0 env hits
7. [https://kasikornvision.com/en/insight/KVision advocate Beacon investment in Alodokter.html](https://kasikornvision.com/en/insight/KVision advocate Beacon investment in Alodokter.html) — `en`, 795 tokens, 0 env hits
8. [https://kasikornvision.com/en/team](https://kasikornvision.com/en/team) — `en`, 179 tokens, 0 env hits
9. [https://kasikornvision.com/en/partners](https://kasikornvision.com/en/partners) — `en`, 966 tokens, 0 env hits
10. [https://kasikornvision.com/vn/home](https://kasikornvision.com/vn/home) — `vi`, 619 tokens, 2 env hits — keywords: `phát triển bền vững`×1, `nước`×1
11. [https://kasikornvision.com/cn/home](https://kasikornvision.com/cn/home) — `en`, 389 tokens, 0 env hits
12. [https://kasikornvision.com/cn/insight/KBank-invests-8-billion-Baht.html](https://kasikornvision.com/cn/insight/KBank-invests-8-billion-Baht.html) — `en`, 816 tokens, 1 env hits — keywords: `environment`×1
13. [https://kasikornvision.com/vn/insight/KBank-invests-8-billion-Baht.html](https://kasikornvision.com/vn/insight/KBank-invests-8-billion-Baht.html) — `en`, 827 tokens, 1 env hits — keywords: `environment`×1
14. [https://kasikornvision.com/id/insight/KBank-invests-8-billion-Baht.html](https://kasikornvision.com/id/insight/KBank-invests-8-billion-Baht.html) — `en`, 824 tokens, 1 env hits — keywords: `environment`×1
15. [https://kasikornvision.com/en/news](https://kasikornvision.com/en/news) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `water` × 2
- `sustainable` × 1
- `phát triển bền vững` × 1
- `nước` × 1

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
