# Word Count Report: https://www.advance.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,168
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://advance.ai/](https://advance.ai/)
- `id` → [https://advance.ai/id/](https://advance.ai/id/)
- `zh` → [https://www.advanceai.com.cn/](https://www.advanceai.com.cn/)

## Sources cited (pages crawled)

1. [https://advance.ai/](https://advance.ai/) — `en`, 800 tokens, 0 env hits
2. [https://advance.ai/about-us](https://advance.ai/about-us) — `en`, 654 tokens, 0 env hits
3. [https://advance.ai/id/about-us](https://advance.ai/id/about-us) — `en`, 654 tokens, 0 env hits
4. [https://advance.ai/2026/02/12/the-onboarding-imperative-how-a-unified-ekyc-platform-is-your-most-powerful-competitive-advantage](https://advance.ai/2026/02/12/the-onboarding-imperative-how-a-unified-ekyc-platform-is-your-most-powerful-competitive-advantage) — `en`, 1,647 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://advance.ai/banking-financial-services](https://advance.ai/banking-financial-services) — `en`, 295 tokens, 0 env hits
6. [https://advance.ai/sharing-economy](https://advance.ai/sharing-economy) — `en`, 556 tokens, 0 env hits
7. [https://advance.ai/advanguard-document-verification](https://advance.ai/advanguard-document-verification) — `en`, 423 tokens, 0 env hits
8. [https://advance.ai/advanguard-identity-verification](https://advance.ai/advanguard-identity-verification) — `en`, 537 tokens, 1 env hits — keywords: `preserving`×1
9. [https://advance.ai/security-compliance](https://advance.ai/security-compliance) — `en`, 393 tokens, 0 env hits
10. [https://advance.ai/e-commerce](https://advance.ai/e-commerce) — `en`, 274 tokens, 0 env hits
11. [https://advance.ai/book-free-demo](https://advance.ai/book-free-demo) — `en`, 85 tokens, 0 env hits
12. [https://advance.ai/id](https://advance.ai/id) — `id`, 813 tokens, 0 env hits
13. [https://advance.ai/fintech](https://advance.ai/fintech) — `en`, 314 tokens, 0 env hits
14. [https://advance.ai/advanguard-face-authentication](https://advance.ai/advanguard-face-authentication) — `en`, 597 tokens, 1 env hits — keywords: `environment`×1
15. [https://advance.ai/customer-stories](https://advance.ai/customer-stories) — `en`, 126 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `preserving` × 1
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
