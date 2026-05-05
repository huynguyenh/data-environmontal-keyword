# Word Count Report: https://www.nestcorp.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,508
- **env_word_count:** 39
- **env_orientation_raw:** 0.71%

## Multi-language alternates declared by site

- `en` → [https://nestcorp.co/en](https://nestcorp.co/en)

## Sources cited (pages crawled)

1. [https://nestcorp.co/en](https://nestcorp.co/en) — `en`, 937 tokens, 8 env hits — keywords: `preserving`×2, `environment`×2, `natural`×1, `preservation`×1, `environments`×1, `energy`×1
2. [https://nestcorp.co/zh](https://nestcorp.co/zh) — `mixed`, 319 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
3. [https://nestcorp.co/](https://nestcorp.co/) — `en`, 937 tokens, 8 env hits — keywords: `preserving`×2, `environment`×2, `natural`×1, `preservation`×1, `environments`×1, `energy`×1
4. [https://nestcorp.co/articles](https://nestcorp.co/articles) — `en`, 520 tokens, 3 env hits — keywords: `energy`×3
5. [https://nestcorp.co/cdn-cgi/l/email-protection](https://nestcorp.co/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://nestcorp.co/articles/compute-power-bottleneck-ai-energy-investment-2026](https://nestcorp.co/articles/compute-power-bottleneck-ai-energy-investment-2026) — `en`, 293 tokens, 8 env hits — keywords: `energy`×6, `sustainability`×1, `water`×1
7. [https://nestcorp.co/articles/ai-infrastructure-private-market-asset-class-2026](https://nestcorp.co/articles/ai-infrastructure-private-market-asset-class-2026) — `en`, 379 tokens, 2 env hits — keywords: `water`×1, `energy`×1
8. [https://nestcorp.co/articles/private-credit-ai-capex-cycle-2026](https://nestcorp.co/articles/private-credit-ai-capex-cycle-2026) — `en`, 282 tokens, 1 env hits — keywords: `preserving`×1
9. [https://nestcorp.co/articles/enterprise-ai-governance-investment-signal-2026](https://nestcorp.co/articles/enterprise-ai-governance-investment-signal-2026) — `en`, 269 tokens, 0 env hits
10. [https://nestcorp.co/articles/ai-productivity-operating-leverage-hype-2026](https://nestcorp.co/articles/ai-productivity-operating-leverage-hype-2026) — `en`, 283 tokens, 0 env hits
11. [https://nestcorp.co/articles/sovereign-ai-national-compute-strategies-2026](https://nestcorp.co/articles/sovereign-ai-national-compute-strategies-2026) — `en`, 262 tokens, 2 env hits — keywords: `energy`×2
12. [https://nestcorp.co/articles/ai-data-centers-real-estate-location-premium-2026](https://nestcorp.co/articles/ai-data-centers-real-estate-location-premium-2026) — `en`, 259 tokens, 3 env hits — keywords: `energy`×2, `water`×1
13. [https://nestcorp.co/articles/semiconductors-beyond-gpus-hidden-ai-supply-chain-2026](https://nestcorp.co/articles/semiconductors-beyond-gpus-hidden-ai-supply-chain-2026) — `en`, 263 tokens, 0 env hits
14. [https://nestcorp.co/articles/cybersecurity-ai-enterprise-defensive-growth-2026](https://nestcorp.co/articles/cybersecurity-ai-enterprise-defensive-growth-2026) — `en`, 262 tokens, 0 env hits
15. [https://nestcorp.co/articles/ai-wealth-management-portfolio-tools-client-experience-2026](https://nestcorp.co/articles/ai-wealth-management-portfolio-tools-client-experience-2026) — `en`, 243 tokens, 2 env hits — keywords: `natural`×1, `preserving`×1

## Env-word breakdown (matched, in original language)

- `energy` × 17
- `preserving` × 6
- `environment` × 5
- `natural` × 3
- `water` × 3
- `preservation` × 2
- `environments` × 2
- `sustainability` × 1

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
