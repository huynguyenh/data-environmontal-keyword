# Word Count Report: https://www.protoslabs.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,321
- **env_word_count:** 54
- **env_orientation_raw:** 0.28%

## Multi-language alternates declared by site

- `en` → [https://protoslabs.io/](https://protoslabs.io/)

## Sources cited (pages crawled)

1. [https://protoslabs.io/](https://protoslabs.io/) — `en`, 2,236 tokens, 8 env hits — keywords: `environment`×7, `environments`×1
2. [https://protoslabs.io/about-us](https://protoslabs.io/about-us) — `en`, 667 tokens, 4 env hits — keywords: `environments`×3, `environment`×1
3. [https://protoslabs.io/ai-as-a-service](https://protoslabs.io/ai-as-a-service) — `en`, 411 tokens, 0 env hits
4. [https://protoslabs.io/platform-tour](https://protoslabs.io/platform-tour) — `en`, 1,357 tokens, 7 env hits — keywords: `environment`×4, `environments`×2, `preserved`×1
5. [https://protoslabs.io/resources](https://protoslabs.io/resources) — `en`, 793 tokens, 11 env hits — keywords: `energy`×9, `environment`×1, `environments`×1
6. [https://protoslabs.io/resources/deep-dive-shanya-packer-as-a-service-shanya-crypter](https://protoslabs.io/resources/deep-dive-shanya-packer-as-a-service-shanya-crypter) — `en`, 2,559 tokens, 3 env hits — keywords: `environments`×2, `environment`×1
7. [https://protoslabs.io/resources/what-we-learned-building-protos-ai-a-cyber-first-agentic-ai-platform](https://protoslabs.io/resources/what-we-learned-building-protos-ai-a-cyber-first-agentic-ai-platform) — `en`, 933 tokens, 1 env hits — keywords: `environments`×1
8. [https://protoslabs.io/data-protection-policy](https://protoslabs.io/data-protection-policy) — `en`, 1,267 tokens, 0 env hits
9. [https://protoslabs.io/eula](https://protoslabs.io/eula) — `en`, 2,555 tokens, 1 env hits — keywords: `natural`×1
10. [https://protoslabs.io/enterprise-architecture](https://protoslabs.io/enterprise-architecture) — `en`, 226 tokens, 0 env hits
11. [https://protoslabs.io/resources/ai-cyber-espionage-anthropic-stops-gtg-1002-attack](https://protoslabs.io/resources/ai-cyber-espionage-anthropic-stops-gtg-1002-attack) — `en`, 935 tokens, 1 env hits — keywords: `environment`×1
12. [https://protoslabs.io/resources/aisuru-botnet-deep-dive](https://protoslabs.io/resources/aisuru-botnet-deep-dive) — `en`, 1,368 tokens, 0 env hits
13. [https://protoslabs.io/resources/apt24-badaudio-supply-chain-espionage-campaign](https://protoslabs.io/resources/apt24-badaudio-supply-chain-espionage-campaign) — `en`, 1,368 tokens, 8 env hits — keywords: `watermark`×7, `environment`×1
14. [https://protoslabs.io/resources/axios-npm-supply-chain-compromise-2026-03-31](https://protoslabs.io/resources/axios-npm-supply-chain-compromise-2026-03-31) — `en`, 1,215 tokens, 10 env hits — keywords: `environment`×7, `environments`×2, `contamination`×1
15. [https://protoslabs.io/resources/deep-dive-analysis-collins-aerospace-ransomware-attack-claimed-by-everest-group](https://protoslabs.io/resources/deep-dive-analysis-collins-aerospace-ransomware-attack-claimed-by-everest-group) — `en`, 1,431 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 23
- `environments` × 12
- `energy` × 9
- `watermark` × 7
- `preserved` × 1
- `natural` × 1
- `contamination` × 1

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
