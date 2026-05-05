# Word Count Report: https://ventures.paribu.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 10
- **language_detected:** tr
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,995
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://ventures.paribu.com/](https://ventures.paribu.com/)

## Sources cited (pages crawled)

1. [https://ventures.paribu.com/](https://ventures.paribu.com/) — `en`, 242 tokens, 0 env hits
2. [https://ventures.paribu.com/clarification-text](https://ventures.paribu.com/clarification-text) — `tr`, 1,606 tokens, 1 env hits — keywords: `environment`×1
3. [https://ventures.paribu.com/explicit-consent](https://ventures.paribu.com/explicit-consent) — `?`, 0 tokens, 0 env hits
4. [https://ventures.paribu.com/lighting-text](https://ventures.paribu.com/lighting-text) — `?`, 0 tokens, 0 env hits
5. [https://ventures.paribu.com/consent-text](https://ventures.paribu.com/consent-text) — `tr`, 493 tokens, 0 env hits
6. [https://ventures.paribu.com/en](https://ventures.paribu.com/en) — `en`, 242 tokens, 0 env hits
7. [https://ventures.paribu.com/tr](https://ventures.paribu.com/tr) — `en`, 209 tokens, 0 env hits
8. [https://ventures.paribu.com/en/clarification-text](https://ventures.paribu.com/en/clarification-text) — `tr`, 1,606 tokens, 1 env hits — keywords: `environment`×1
9. [https://ventures.paribu.com/en/consent-text](https://ventures.paribu.com/en/consent-text) — `tr`, 493 tokens, 0 env hits
10. [https://ventures.paribu.com/tr/clarification-text](https://ventures.paribu.com/tr/clarification-text) — `tr`, 1,606 tokens, 1 env hits — keywords: `environment`×1
11. [https://ventures.paribu.com/tr/consent-text](https://ventures.paribu.com/tr/consent-text) — `tr`, 493 tokens, 0 env hits
12. [https://ventures.paribu.com/tr/iletisim](https://ventures.paribu.com/tr/iletisim) — `tr`, 5 tokens, 0 env hits
13. [https://ventures.paribu.com/cdn-cgi/l/email-protection](https://ventures.paribu.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
14. [https://ventures.paribu.com/www.paribu.com](https://ventures.paribu.com/www.paribu.com) — `?`, 0 tokens, 0 env hits
15. [https://ventures.paribu.com/en/www.paribu.com](https://ventures.paribu.com/en/www.paribu.com) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3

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
