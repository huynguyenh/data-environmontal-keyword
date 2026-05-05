# Word Count Report: https://www.sknetworks.co.kr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 7,363
- **env_word_count:** 50
- **env_orientation_raw:** 0.68%

## Multi-language alternates declared by site

- `ko` → [https://sknetworks.co.kr/](https://sknetworks.co.kr/)

## Sources cited (pages crawled)

1. [https://sknetworks.co.kr/](https://sknetworks.co.kr/) — `ko`, 156 tokens, 2 env hits — keywords: `sustainability`×2
2. [https://sknetworks.co.kr/sustainability/reference-room/reports-and-policies](https://sknetworks.co.kr/sustainability/reference-room/reports-and-policies) — `ko`, 42 tokens, 2 env hits — keywords: `sustainability`×2
3. [https://sknetworks.co.kr/esg](https://sknetworks.co.kr/esg) — `ko`, 80 tokens, 5 env hits — keywords: `sustainability`×4, `carbon`×1
4. [https://sknetworks.co.kr/sustainability/society/information-protection-and-security](https://sknetworks.co.kr/sustainability/society/information-protection-and-security) — `ko`, 106 tokens, 2 env hits — keywords: `sustainability`×2
5. [https://sknetworks.co.kr/sustainability/society/member-happiness](https://sknetworks.co.kr/sustainability/society/member-happiness) — `ko`, 80 tokens, 2 env hits — keywords: `sustainability`×2
6. [https://sknetworks.co.kr/sustainability/social-value/double-botoom-line](https://sknetworks.co.kr/sustainability/social-value/double-botoom-line) — `ko`, 89 tokens, 2 env hits — keywords: `sustainability`×2
7. [https://sknetworks.co.kr/sustainability/environment/management](https://sknetworks.co.kr/sustainability/environment/management) — `ko`, 104 tokens, 2 env hits — keywords: `sustainability`×2
8. [https://sknetworks.co.kr/sustainability/summary](https://sknetworks.co.kr/sustainability/summary) — `ko`, 80 tokens, 5 env hits — keywords: `sustainability`×4, `carbon`×1
9. [https://sknetworks.co.kr/sustainability/social-value/result](https://sknetworks.co.kr/sustainability/social-value/result) — `ko`, 531 tokens, 10 env hits — keywords: `environmental`×8, `sustainability`×2
10. [https://sknetworks.co.kr/sustainability/environment/climate-change](https://sknetworks.co.kr/sustainability/environment/climate-change) — `ko`, 445 tokens, 2 env hits — keywords: `sustainability`×2
11. [https://sknetworks.co.kr/sustainability/governance/structure](https://sknetworks.co.kr/sustainability/governance/structure) — `ko`, 4,695 tokens, 3 env hits — keywords: `sustainability`×2, `energy`×1
12. [https://sknetworks.co.kr/sustainability/society/safety-and-health](https://sknetworks.co.kr/sustainability/society/safety-and-health) — `ko`, 113 tokens, 2 env hits — keywords: `sustainability`×2
13. [https://sknetworks.co.kr/sustainability/governance/ethical-management](https://sknetworks.co.kr/sustainability/governance/ethical-management) — `ko`, 345 tokens, 2 env hits — keywords: `sustainability`×2
14. [https://sknetworks.co.kr/sustainability/reference-room/awards-and-certifications](https://sknetworks.co.kr/sustainability/reference-room/awards-and-certifications) — `ko`, 50 tokens, 2 env hits — keywords: `sustainability`×2
15. [https://sknetworks.co.kr/sustainability/society/stake-holder-happiness](https://sknetworks.co.kr/sustainability/society/stake-holder-happiness) — `ko`, 447 tokens, 7 env hits — keywords: `sustainable`×3, `sustainability`×2, `environment`×1, `water`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 34
- `environmental` × 8
- `sustainable` × 3
- `carbon` × 2
- `energy` × 1
- `environment` × 1
- `water` × 1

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
