# Word Count Report: https://www.dholakiaventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,043
- **env_word_count:** 22
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://dholakiaventures.com/](https://dholakiaventures.com/)

## Sources cited (pages crawled)

1. [https://dholakiaventures.com/](https://dholakiaventures.com/) — `en`, 1,020 tokens, 8 env hits — keywords: `sustainable`×4, `energy`×2, `carbon`×2
2. [https://dholakiaventures.com/syndicate](https://dholakiaventures.com/syndicate) — `en`, 942 tokens, 0 env hits
3. [https://dholakiaventures.com/teams](https://dholakiaventures.com/teams) — `en`, 73 tokens, 0 env hits
4. [https://dholakiaventures.com/pitch-to-us](https://dholakiaventures.com/pitch-to-us) — `en`, 23 tokens, 0 env hits
5. [https://dholakiaventures.com/events](https://dholakiaventures.com/events) — `en`, 410 tokens, 0 env hits
6. [https://dholakiaventures.com/portfolios](https://dholakiaventures.com/portfolios) — `en`, 2,252 tokens, 10 env hits — keywords: `energy`×5, `natural`×1, `environment`×1, `sustainable`×1, `climate`×1, `carbon`×1
7. [https://dholakiaventures.com/stories](https://dholakiaventures.com/stories) — `en`, 391 tokens, 0 env hits
8. [https://dholakiaventures.com/story/dialect-based-ott-platform-stage-raises-rs-40-crore-in-funding-round-led-by-blume-ventures](https://dholakiaventures.com/story/dialect-based-ott-platform-stage-raises-rs-40-crore-in-funding-round-led-by-blume-ventures) — `en`, 461 tokens, 0 env hits
9. [https://dholakiaventures.com/story/vernacular-edtech-platform-vidyakul-raises-funding-from-dholakia-ventures](https://dholakiaventures.com/story/vernacular-edtech-platform-vidyakul-raises-funding-from-dholakia-ventures) — `en`, 710 tokens, 0 env hits
10. [https://dholakiaventures.com/story/we-founder-circle-the-startup-investment-platform-leads-usd-250k-seed-round-in-saas-based-startup-karnival](https://dholakiaventures.com/story/we-founder-circle-the-startup-investment-platform-leads-usd-250k-seed-round-in-saas-based-startup-karnival) — `en`, 1,086 tokens, 3 env hits — keywords: `energy`×3
11. [https://dholakiaventures.com/member/dravya-dholakia](https://dholakiaventures.com/member/dravya-dholakia) — `en`, 111 tokens, 0 env hits
12. [https://dholakiaventures.com/member/nitin-savaliya](https://dholakiaventures.com/member/nitin-savaliya) — `en`, 162 tokens, 0 env hits
13. [https://dholakiaventures.com/member/dixita-jariwala](https://dholakiaventures.com/member/dixita-jariwala) — `en`, 110 tokens, 0 env hits
14. [https://dholakiaventures.com/member/viraj-shah](https://dholakiaventures.com/member/viraj-shah) — `en`, 187 tokens, 0 env hits
15. [https://dholakiaventures.com/member/nishant-batra](https://dholakiaventures.com/member/nishant-batra) — `en`, 105 tokens, 1 env hits — keywords: `climate`×1

## Env-word breakdown (matched, in original language)

- `energy` × 10
- `sustainable` × 5
- `carbon` × 3
- `climate` × 2
- `natural` × 1
- `environment` × 1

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
