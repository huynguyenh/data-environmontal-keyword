# Word Count Report: https://www.alliance.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,344
- **env_word_count:** 15
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://alliance.xyz/](https://alliance.xyz/)

## Sources cited (pages crawled)

1. [https://alliance.xyz/](https://alliance.xyz/) — `en`, 2,179 tokens, 1 env hits — keywords: `energy`×1
2. [https://alliance.xyz/apply](https://alliance.xyz/apply) — `en`, 34 tokens, 0 env hits
3. [https://alliance.xyz/essays](https://alliance.xyz/essays) — `en`, 651 tokens, 0 env hits
4. [https://alliance.xyz/essays/unlikely-allies](https://alliance.xyz/essays/unlikely-allies) — `en`, 1,052 tokens, 4 env hits — keywords: `air`×2, `water`×2
5. [https://alliance.xyz/essays/fintech-rfs](https://alliance.xyz/essays/fintech-rfs) — `en`, 319 tokens, 0 env hits
6. [https://alliance.xyz/essays/youre-vibe-coding-wrong](https://alliance.xyz/essays/youre-vibe-coding-wrong) — `en`, 1,734 tokens, 1 env hits — keywords: `natural`×1
7. [https://alliance.xyz/swe-jobs](https://alliance.xyz/swe-jobs) — `en`, 99 tokens, 0 env hits
8. [https://alliance.xyz/companies](https://alliance.xyz/companies) — `en`, 1,116 tokens, 3 env hits — keywords: `carbon`×1, `energy`×1, `environment`×1
9. [https://alliance.xyz/essays/crypto-startup-trends-24](https://alliance.xyz/essays/crypto-startup-trends-24) — `en`, 599 tokens, 0 env hits
10. [https://alliance.xyz/essays/do-things-that-dont-scale-crypto-edition](https://alliance.xyz/essays/do-things-that-dont-scale-crypto-edition) — `en`, 4,310 tokens, 2 env hits — keywords: `natural`×2
11. [https://alliance.xyz/essays/timeline-to-autonomous-ai](https://alliance.xyz/essays/timeline-to-autonomous-ai) — `en`, 1,450 tokens, 1 env hits — keywords: `environment`×1
12. [https://alliance.xyz/essays/what-are-ai-evaluations](https://alliance.xyz/essays/what-are-ai-evaluations) — `en`, 2,463 tokens, 0 env hits
13. [https://alliance.xyz/essays/single-agent-vs.-multi-agent](https://alliance.xyz/essays/single-agent-vs.-multi-agent) — `en`, 1,407 tokens, 0 env hits
14. [https://alliance.xyz/essays/shopping-is-dead-ai-is-taking-over](https://alliance.xyz/essays/shopping-is-dead-ai-is-taking-over) — `en`, 1,863 tokens, 2 env hits — keywords: `natural`×2
15. [https://alliance.xyz/essays/the-compact-llm-disruption](https://alliance.xyz/essays/the-compact-llm-disruption) — `en`, 1,068 tokens, 1 env hits — keywords: `environments`×1

## Env-word breakdown (matched, in original language)

- `natural` × 5
- `energy` × 2
- `air` × 2
- `water` × 2
- `environment` × 2
- `carbon` × 1
- `environments` × 1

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
