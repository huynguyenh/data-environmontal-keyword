# Word Count Report: https://www.nanolumi.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,491
- **env_word_count:** 34
- **env_orientation_raw:** 0.76%

## Multi-language alternates declared by site

- `en` → [https://nanolumi.com/](https://nanolumi.com/)

## Sources cited (pages crawled)

1. [https://nanolumi.com/](https://nanolumi.com/) — `en`, 401 tokens, 1 env hits — keywords: `energy`×1
2. [https://nanolumi.com/about-us](https://nanolumi.com/about-us) — `en`, 629 tokens, 6 env hits — keywords: `sustainability`×2, `carbon`×2, `sustainable`×2
3. [https://nanolumi.com/sustainability](https://nanolumi.com/sustainability) — `en`, 410 tokens, 15 env hits — keywords: `sustainability`×8, `carbon`×4, `sustainable`×2, `energy`×1
4. [https://nanolumi.com/technology](https://nanolumi.com/technology) — `en`, 419 tokens, 3 env hits — keywords: `sustainability`×2, `preserve`×1
5. [https://nanolumi.com/luminicell](https://nanolumi.com/luminicell) — `en`, 462 tokens, 2 env hits — keywords: `emission`×1, `toxic`×1
6. [https://nanolumi.com/news](https://nanolumi.com/news) — `en`, 88 tokens, 0 env hits
7. [https://nanolumi.com/partnerships](https://nanolumi.com/partnerships) — `en`, 207 tokens, 1 env hits — keywords: `energy`×1
8. [https://nanolumi.com/team](https://nanolumi.com/team) — `en`, 122 tokens, 0 env hits
9. [https://nanolumi.com/reyal](https://nanolumi.com/reyal) — `en`, 546 tokens, 1 env hits — keywords: `environments`×1
10. [https://nanolumi.com/search](https://nanolumi.com/search) — `en`, 47 tokens, 0 env hits
11. [https://nanolumi.com/posts](https://nanolumi.com/posts) — `en`, 53 tokens, 0 env hits
12. [https://nanolumi.com/posts/powering-a-greener-tomorrow-reyals-role-in-changi-airports-renewable-diesel-journey](https://nanolumi.com/posts/powering-a-greener-tomorrow-reyals-role-in-changi-airports-renewable-diesel-journey) — `en`, 430 tokens, 5 env hits — keywords: `emissions`×1, `energy`×1, `sustainability`×1, `waste`×1, `sustainable`×1
13. [https://nanolumi.com/posts/shedding-new-light-on-industry-challenges-with-advanced-luminescent-materials](https://nanolumi.com/posts/shedding-new-light-on-industry-challenges-with-advanced-luminescent-materials) — `en`, 331 tokens, 0 env hits
14. [https://nanolumi.com/posts/reinforcing-our-commitment-to-quality](https://nanolumi.com/posts/reinforcing-our-commitment-to-quality) — `en`, 346 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 13
- `carbon` × 6
- `sustainable` × 5
- `energy` × 4
- `preserve` × 1
- `emission` × 1
- `toxic` × 1
- `environments` × 1
- `emissions` × 1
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
