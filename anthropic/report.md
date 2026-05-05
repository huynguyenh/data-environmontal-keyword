# Word Count Report: https://www.anthropic.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 23,291
- **env_word_count:** 31
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://anthropic.com/](https://anthropic.com/)

## Sources cited (pages crawled)

1. [https://anthropic.com/](https://anthropic.com/) — `en`, 173 tokens, 0 env hits
2. [https://anthropic.com/responsible-scaling-policy](https://anthropic.com/responsible-scaling-policy) — `en`, 3,177 tokens, 3 env hits — keywords: `environments`×2, `environment`×1
3. [https://anthropic.com/responsible-disclosure-policy](https://anthropic.com/responsible-disclosure-policy) — `en`, 1,395 tokens, 0 env hits
4. [https://anthropic.com/about-anthropic-interviewer](https://anthropic.com/about-anthropic-interviewer) — `en`, 378 tokens, 0 env hits
5. [https://anthropic.com/research/impact-software-development](https://anthropic.com/research/impact-software-development) — `en`, 2,397 tokens, 2 env hits — keywords: `environmental`×1, `natural`×1
6. [https://anthropic.com/research/labor-market-impacts](https://anthropic.com/research/labor-market-impacts) — `en`, 4,418 tokens, 0 env hits
7. [https://anthropic.com/research/values-wild](https://anthropic.com/research/values-wild) — `en`, 1,751 tokens, 0 env hits
8. [https://anthropic.com/responsible-scaling-policy/updates](https://anthropic.com/responsible-scaling-policy/updates) — `en`, 591 tokens, 2 env hits — keywords: `environment`×2
9. [https://anthropic.com/responsible-scaling-policy/rsp-v3-0](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) — `?`, 0 tokens, 0 env hits
10. [https://anthropic.com/responsible-scaling-policy/roadmap](https://anthropic.com/responsible-scaling-policy/roadmap) — `en`, 4,498 tokens, 16 env hits — keywords: `environments`×11, `environment`×3, `energy`×2
11. [https://anthropic.com/product/claude-code](https://anthropic.com/product/claude-code) — `en`, 880 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
12. [https://anthropic.com/product/claude-cowork](https://anthropic.com/product/claude-cowork) — `en`, 603 tokens, 0 env hits
13. [https://anthropic.com/company](https://anthropic.com/company) — `en`, 1,010 tokens, 0 env hits
14. [https://anthropic.com/features/claude-on-mars](https://anthropic.com/features/claude-on-mars) — `en`, 1,408 tokens, 6 env hits — keywords: `solar`×3, `water`×2, `climate`×1
15. [https://anthropic.com/events](https://anthropic.com/events) — `en`, 612 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 13
- `environment` × 7
- `solar` × 3
- `natural` × 2
- `energy` × 2
- `water` × 2
- `environmental` × 1
- `climate` × 1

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
