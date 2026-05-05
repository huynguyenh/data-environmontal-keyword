# Word Count Report: https://www.vertexventures.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,225
- **env_word_count:** 33
- **env_orientation_raw:** 0.78%

## Multi-language alternates declared by site

- `en` → [https://vertexventures.sg/](https://vertexventures.sg/)

## Sources cited (pages crawled)

1. [https://vertexventures.sg/](https://vertexventures.sg/) — `en`, 720 tokens, 4 env hits — keywords: `sustainability`×3, `climate`×1
2. [https://vertexventures.sg/impact](https://vertexventures.sg/impact) — `en`, 480 tokens, 7 env hits — keywords: `waste`×2, `climate`×1, `carbon`×1, `emissions`×1, `recycled`×1, `sustainable`×1
3. [https://vertexventures.sg/esg](https://vertexventures.sg/esg) — `en`, 373 tokens, 9 env hits — keywords: `environmental`×2, `environment`×1, `energy`×1, `pollution`×1, `climate`×1, `waste`×1, `natural`×1, `preservation`×1
4. [https://vertexventures.sg/team-members/clarissa-kartika](https://vertexventures.sg/team-members/clarissa-kartika) — `en`, 251 tokens, 0 env hits
5. [https://vertexventures.sg/projects/glowroad](https://vertexventures.sg/projects/glowroad) — `en`, 199 tokens, 0 env hits
6. [https://vertexventures.sg/projects/kissht](https://vertexventures.sg/projects/kissht) — `en`, 215 tokens, 0 env hits
7. [https://vertexventures.sg/projects/attentive](https://vertexventures.sg/projects/attentive) — `en`, 246 tokens, 1 env hits — keywords: `landscaping`×1
8. [https://vertexventures.sg/projects/licious](https://vertexventures.sg/projects/licious) — `en`, 193 tokens, 0 env hits
9. [https://vertexventures.sg/projects/sunday](https://vertexventures.sg/projects/sunday) — `en`, 237 tokens, 3 env hits — keywords: `energy`×2, `solar`×1
10. [https://vertexventures.sg/projects/active-intelligence](https://vertexventures.sg/projects/active-intelligence) — `en`, 213 tokens, 4 env hits — keywords: `energy`×2, `natural`×1, `solar`×1
11. [https://vertexventures.sg/projects/lenity](https://vertexventures.sg/projects/lenity) — `en`, 197 tokens, 3 env hits — keywords: `energy`×2, `solar`×1
12. [https://vertexventures.sg/projects/hotelogix](https://vertexventures.sg/projects/hotelogix) — `en`, 177 tokens, 0 env hits
13. [https://vertexventures.sg/projects/omo](https://vertexventures.sg/projects/omo) — `en`, 199 tokens, 2 env hits — keywords: `waterproof`×1, `environment`×1
14. [https://vertexventures.sg/team-members/jessica-koh](https://vertexventures.sg/team-members/jessica-koh) — `en`, 325 tokens, 0 env hits
15. [https://vertexventures.sg/projects/17-live](https://vertexventures.sg/projects/17-live) — `en`, 200 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 7
- `sustainability` × 3
- `climate` × 3
- `waste` × 3
- `solar` × 3
- `environmental` × 2
- `environment` × 2
- `natural` × 2
- `carbon` × 1
- `emissions` × 1
- `recycled` × 1
- `sustainable` × 1
- `pollution` × 1
- `preservation` × 1
- `landscaping` × 1
- `waterproof` × 1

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
