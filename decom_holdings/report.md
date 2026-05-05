# Word Count Report: https://www.decomh.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 2,809
- **env_word_count:** 22
- **env_orientation_raw:** 0.78%

## Multi-language alternates declared by site

- `vi` → [https://decomh.com/](https://decomh.com/)

## Sources cited (pages crawled)

1. [https://decomh.com/](https://decomh.com/) — `vi`, 393 tokens, 8 env hits — keywords: `hệ sinh thái`×5, `bền vững`×3
2. [https://decomh.com//about-us](https://decomh.com//about-us) — `vi`, 268 tokens, 2 env hits — keywords: `hệ sinh thái`×1, `bền vững`×1
3. [https://decomh.com/about-us](https://decomh.com/about-us) — `vi`, 268 tokens, 2 env hits — keywords: `hệ sinh thái`×1, `bền vững`×1
4. [https://decomh.com/our-services](https://decomh.com/our-services) — `vi`, 452 tokens, 5 env hits — keywords: `hệ sinh thái`×2, `tiết kiệm năng lượng`×1, `phát triển bền vững`×1, `môi trường`×1
5. [https://decomh.com/sample-home-page](https://decomh.com/sample-home-page) — `en`, 62 tokens, 0 env hits
6. [https://decomh.com/cdn-cgi/content?id=vVguZLNCcpWhLJImmy_tzK7HnvVmSH7PFSS7dw4cksQ-1777994949.5505867-1.0.1.1-qOgCVzFbUzRaepSANodVMOH5td56jE2XjfVjq7NUx5Y](https://decomh.com/cdn-cgi/content?id=vVguZLNCcpWhLJImmy_tzK7HnvVmSH7PFSS7dw4cksQ-1777994949.5505867-1.0.1.1-qOgCVzFbUzRaepSANodVMOH5td56jE2XjfVjq7NUx5Y) — `en`, 463 tokens, 5 env hits — keywords: `sustainable`×2, `environmental`×1, `sustainability`×1, `waste`×1
7. [https://decomh.com/sample-page](https://decomh.com/sample-page) — `en`, 220 tokens, 0 env hits
8. [https://decomh.com/shop](https://decomh.com/shop) — `vi`, 72 tokens, 0 env hits
9. [https://decomh.com/icons-2](https://decomh.com/icons-2) — `en`, 61 tokens, 0 env hits
10. [https://decomh.com/our-team-02](https://decomh.com/our-team-02) — `en`, 103 tokens, 0 env hits
11. [https://decomh.com/porfolio-01-2](https://decomh.com/porfolio-01-2) — `en`, 73 tokens, 0 env hits
12. [https://decomh.com/porfolio-02-2](https://decomh.com/porfolio-02-2) — `en`, 71 tokens, 0 env hits
13. [https://decomh.com/blog](https://decomh.com/blog) — `en`, 120 tokens, 0 env hits
14. [https://decomh.com/our-team-01](https://decomh.com/our-team-01) — `en`, 123 tokens, 0 env hits
15. [https://decomh.com/test-2](https://decomh.com/test-2) — `en`, 60 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `hệ sinh thái` × 9
- `bền vững` × 5
- `sustainable` × 2
- `tiết kiệm năng lượng` × 1
- `phát triển bền vững` × 1
- `môi trường` × 1
- `environmental` × 1
- `sustainability` × 1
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
