# Word Count Report: https://quantmatter.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 34,008
- **env_word_count:** 24
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://quantmatter.com/](https://quantmatter.com/)

## Sources cited (pages crawled)

1. [https://quantmatter.com/](https://quantmatter.com/) — `en`, 898 tokens, 0 env hits
2. [https://quantmatter.com/market-making-solution](https://quantmatter.com/market-making-solution) — `en`, 124 tokens, 0 env hits
3. [https://quantmatter.com/treasury-management](https://quantmatter.com/treasury-management) — `en`, 216 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://quantmatter.com/prop-trading](https://quantmatter.com/prop-trading) — `en`, 104 tokens, 0 env hits
5. [https://quantmatter.com/blog](https://quantmatter.com/blog) — `en`, 162 tokens, 0 env hits
6. [https://quantmatter.com/?page_id=1685](https://quantmatter.com/?page_id=1685) — `?`, 0 tokens, 0 env hits
7. [https://quantmatter.com/trader-seed-program](https://quantmatter.com/trader-seed-program) — `en`, 148 tokens, 0 env hits
8. [https://quantmatter.com/da-vinci-trading-guide-key-benefits-and-hidden-risks-explained](https://quantmatter.com/da-vinci-trading-guide-key-benefits-and-hidden-risks-explained) — `en`, 2,959 tokens, 1 env hits — keywords: `environment`×1
9. [https://quantmatter.com/ai-company-in-singapore](https://quantmatter.com/ai-company-in-singapore) — `en`, 3,308 tokens, 6 env hits — keywords: `energy`×3, `environments`×1, `environment`×1, `environmentally`×1
10. [https://quantmatter.com/best-ai-development-company](https://quantmatter.com/best-ai-development-company) — `en`, 5,978 tokens, 4 env hits — keywords: `environments`×3, `waste`×1
11. [https://quantmatter.com/what-is-quant-developer-skills-and-responsibilities](https://quantmatter.com/what-is-quant-developer-skills-and-responsibilities) — `en`, 4,420 tokens, 2 env hits — keywords: `environments`×2
12. [https://quantmatter.com/what-is-a-validator-definition-and-impact-on-crypto-transactions](https://quantmatter.com/what-is-a-validator-definition-and-impact-on-crypto-transactions) — `en`, 4,496 tokens, 6 env hits — keywords: `energy`×3, `energy-efficient`×2, `preserving`×1
13. [https://quantmatter.com/what-is-a-ddos-attack-techniques-impact-and-prevention-strategies](https://quantmatter.com/what-is-a-ddos-attack-techniques-impact-and-prevention-strategies) — `en`, 4,873 tokens, 0 env hits
14. [https://quantmatter.com/all-about-algorithmic-trading-that-you-should-know](https://quantmatter.com/all-about-algorithmic-trading-that-you-should-know) — `en`, 2,818 tokens, 0 env hits
15. [https://quantmatter.com/10-facts-about-investing-you-should-know](https://quantmatter.com/10-facts-about-investing-you-should-know) — `en`, 3,504 tokens, 4 env hits — keywords: `erode`×2, `environment`×1, `waters`×1

## Env-word breakdown (matched, in original language)

- `environments` × 6
- `energy` × 6
- `environment` × 3
- `energy-efficient` × 2
- `erode` × 2
- `sustainable` × 1
- `environmentally` × 1
- `waste` × 1
- `preserving` × 1
- `waters` × 1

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
