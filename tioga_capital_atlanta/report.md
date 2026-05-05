# Word Count Report: https://tiogacap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,161
- **env_word_count:** 3
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://tiogacap.com/](https://tiogacap.com/)

## Sources cited (pages crawled)

1. [https://tiogacap.com/](https://tiogacap.com/) — `en`, 319 tokens, 1 env hits — keywords: `preservation`×1
2. [https://tiogacap.com/about](https://tiogacap.com/about) — `en`, 213 tokens, 0 env hits
3. [https://tiogacap.com/about/placeholder2](https://tiogacap.com/about/placeholder2) — `en`, 36 tokens, 0 env hits
4. [https://tiogacap.com/sample-investments](https://tiogacap.com/sample-investments) — `en`, 286 tokens, 0 env hits
5. [https://tiogacap.com/team-member/porter-hill](https://tiogacap.com/team-member/porter-hill) — `en`, 99 tokens, 0 env hits
6. [https://tiogacap.com/investment-strategies](https://tiogacap.com/investment-strategies) — `en`, 167 tokens, 2 env hits — keywords: `preservation`×2
7. [https://tiogacap.com/team-member/sam-armstrong](https://tiogacap.com/team-member/sam-armstrong) — `en`, 101 tokens, 0 env hits
8. [https://tiogacap.com/team-member/john-bradner](https://tiogacap.com/team-member/john-bradner) — `en`, 134 tokens, 0 env hits
9. [https://tiogacap.com/team-member/michael-fallaize](https://tiogacap.com/team-member/michael-fallaize) — `en`, 117 tokens, 0 env hits
10. [https://tiogacap.com/team-member/amber-pounds](https://tiogacap.com/team-member/amber-pounds) — `en`, 108 tokens, 0 env hits
11. [https://tiogacap.com/team-member/taylor-moister](https://tiogacap.com/team-member/taylor-moister) — `en`, 158 tokens, 0 env hits
12. [https://tiogacap.com/team-member/paxton-griffin](https://tiogacap.com/team-member/paxton-griffin) — `en`, 105 tokens, 0 env hits
13. [https://tiogacap.com/news](https://tiogacap.com/news) — `en`, 245 tokens, 0 env hits
14. [https://tiogacap.com/team-member/paxton-griffin/headshot-placeholder-1](https://tiogacap.com/team-member/paxton-griffin/headshot-placeholder-1) — `en`, 33 tokens, 0 env hits
15. [https://tiogacap.com/?attachment_id=180](https://tiogacap.com/?attachment_id=180) — `en`, 40 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preservation` × 3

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
