# Word Count Report: https://www.dlholdings.co.kr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 2,238
- **env_word_count:** 43
- **env_orientation_raw:** 1.92%

## Multi-language alternates declared by site

- `ko` → [https://dlholdings.co.kr/ko/index.do](https://dlholdings.co.kr/ko/index.do)

## Sources cited (pages crawled)

1. [https://dlholdings.co.kr/ko/index.do](https://dlholdings.co.kr/ko/index.do) — `mixed`, 13 tokens, 0 env hits
2. [https://dlholdings.co.kr/ko/dl/ethic/ethicInfo.do](https://dlholdings.co.kr/ko/dl/ethic/ethicInfo.do) — `ko`, 35 tokens, 0 env hits
3. [https://dlholdings.co.kr/ko/dl/sustain/esgStrate.do](https://dlholdings.co.kr/ko/dl/sustain/esgStrate.do) — `ko`, 86 tokens, 8 env hits — keywords: `sustainable`×6, `environmental`×1, `energy`×1
4. [https://dlholdings.co.kr/ko/dl/ethic/ethicRule.do](https://dlholdings.co.kr/ko/dl/ethic/ethicRule.do) — `ko`, 93 tokens, 0 env hits
5. [https://dlholdings.co.kr/ko/dl/ethic/iso.do](https://dlholdings.co.kr/ko/dl/ethic/iso.do) — `ko`, 39 tokens, 0 env hits
6. [https://dlholdings.co.kr/ko/dl/ethic/cp.do](https://dlholdings.co.kr/ko/dl/ethic/cp.do) — `ko`, 682 tokens, 0 env hits
7. [https://dlholdings.co.kr/ko/dl/sustain/environment.do](https://dlholdings.co.kr/ko/dl/sustain/environment.do) — `ko`, 36 tokens, 0 env hits
8. [https://dlholdings.co.kr/ko/dl/sustain/esg.do](https://dlholdings.co.kr/ko/dl/sustain/esg.do) — `mixed`, 33 tokens, 0 env hits
9. [https://dlholdings.co.kr/ko/ir/overview.do](https://dlholdings.co.kr/ko/ir/overview.do) — `ko`, 54 tokens, 0 env hits
10. [https://dlholdings.co.kr/ko/sitemap.do](https://dlholdings.co.kr/ko/sitemap.do) — `ko`, 14 tokens, 0 env hits
11. [https://dlholdings.co.kr/ko/ir/finance/balanceSheet.do](https://dlholdings.co.kr/ko/ir/finance/balanceSheet.do) — `ko`, 218 tokens, 0 env hits
12. [https://dlholdings.co.kr/ko/ir/govern/info.do](https://dlholdings.co.kr/ko/ir/govern/info.do) — `ko`, 287 tokens, 0 env hits
13. [https://dlholdings.co.kr/ko/dl/identity.do](https://dlholdings.co.kr/ko/dl/identity.do) — `ko`, 107 tokens, 0 env hits
14. [https://dlholdings.co.kr/en/index.do](https://dlholdings.co.kr/en/index.do) — `en`, 20 tokens, 1 env hits — keywords: `energy`×1
15. [https://dlholdings.co.kr/en/dl/sustain/esgStrate.do](https://dlholdings.co.kr/en/dl/sustain/esgStrate.do) — `en`, 521 tokens, 34 env hits — keywords: `sustainable`×11, `eco-friendly`×7, `environment`×5, `energy`×4, `carbon`×2, `waste`×2, `sustainability`×1, `environmental`×1, `emissions`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 17
- `eco-friendly` × 7
- `energy` × 6
- `environment` × 5
- `environmental` × 2
- `carbon` × 2
- `waste` × 2
- `sustainability` × 1
- `emissions` × 1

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
