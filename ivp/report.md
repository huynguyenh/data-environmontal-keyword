# Word Count Report: https://www.ivp.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,938
- **env_word_count:** 8
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://ivp.com/](https://ivp.com/)

## Sources cited (pages crawled)

1. [https://ivp.com/](https://ivp.com/) — `en`, 42 tokens, 0 env hits
2. [https://ivp.com/content](https://ivp.com/content) — `en`, 139 tokens, 0 env hits
3. [https://ivp.com/sitemap](https://ivp.com/sitemap) — `en`, 465 tokens, 0 env hits
4. [https://ivp.com/portfolio](https://ivp.com/portfolio) — `en`, 45 tokens, 0 env hits
5. [https://ivp.com/team](https://ivp.com/team) — `en`, 286 tokens, 0 env hits
6. [https://ivp.com/content/magical-moments-in-ai-products](https://ivp.com/content/magical-moments-in-ai-products) — `en`, 1,522 tokens, 1 env hits — keywords: `energy`×1
7. [https://ivp.com/content/langchain-the-platform-for-the-enterprise-ai-agent-era](https://ivp.com/content/langchain-the-platform-for-the-enterprise-ai-agent-era) — `en`, 472 tokens, 0 env hits
8. [https://ivp.com/content/cape-security-at-the-mobile-core](https://ivp.com/content/cape-security-at-the-mobile-core) — `en`, 605 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
9. [https://ivp.com/content/privileged-access-is-broken-venice-fixes-it](https://ivp.com/content/privileged-access-is-broken-venice-fixes-it) — `en`, 389 tokens, 0 env hits
10. [https://ivp.com/content/solace-health-adds-a-healthy-dose-of-humanity-to-healthcare](https://ivp.com/content/solace-health-adds-a-healthy-dose-of-humanity-to-healthcare) — `en`, 607 tokens, 0 env hits
11. [https://ivp.com/content/gamma-business-storytelling-made-beautifully-simple](https://ivp.com/content/gamma-business-storytelling-made-beautifully-simple) — `en`, 329 tokens, 2 env hits — keywords: `wasting`×1, `natural`×1
12. [https://ivp.com/content/genlogs-seeing-the-road-clearly](https://ivp.com/content/genlogs-seeing-the-road-clearly) — `en`, 603 tokens, 0 env hits
13. [https://ivp.com/content/kalshi-the-everything-exchange](https://ivp.com/content/kalshi-the-everything-exchange) — `en`, 639 tokens, 2 env hits — keywords: `carbon`×1, `climate`×1
14. [https://ivp.com/content/wonderful-agents-for-the-international-enterprise](https://ivp.com/content/wonderful-agents-for-the-international-enterprise) — `en`, 387 tokens, 1 env hits — keywords: `natural`×1
15. [https://ivp.com/content/from-stockholm-to-the-stock-market-klarnas-remarkable-journey-to-ipo](https://ivp.com/content/from-stockholm-to-the-stock-market-klarnas-remarkable-journey-to-ipo) — `en`, 408 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 2
- `energy` × 1
- `environment` × 1
- `environments` × 1
- `wasting` × 1
- `carbon` × 1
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
