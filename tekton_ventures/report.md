# Word Count Report: https://www.tektonventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,384
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://tektonventures.com/](https://tektonventures.com/)

## Sources cited (pages crawled)

1. [https://tektonventures.com/](https://tektonventures.com/) — `en`, 1,004 tokens, 0 env hits
2. [https://tektonventures.com/about-us](https://tektonventures.com/about-us) — `en`, 1,545 tokens, 0 env hits
3. [https://tektonventures.com/impact](https://tektonventures.com/impact) — `en`, 193 tokens, 2 env hits — keywords: `energy`×1, `environmental`×1
4. [https://tektonventures.com/portfolio](https://tektonventures.com/portfolio) — `en`, 262 tokens, 0 env hits
5. [https://tektonventures.com/hello-world](https://tektonventures.com/hello-world) — `en`, 30 tokens, 0 env hits
6. [https://tektonventures.com/news/toss-eyes-us-listing](https://tektonventures.com/news/toss-eyes-us-listing) — `en`, 20 tokens, 0 env hits
7. [https://tektonventures.com/news/toss-achieves-record-revenue-and-first-quarterly-profit-in-h1-2024](https://tektonventures.com/news/toss-achieves-record-revenue-and-first-quarterly-profit-in-h1-2024) — `en`, 34 tokens, 0 env hits
8. [https://tektonventures.com/news/south-korean-financial-super-app-toss-closes-405m-series-g-as-valuation-rises-7](https://tektonventures.com/news/south-korean-financial-super-app-toss-closes-405m-series-g-as-valuation-rises-7) — `en`, 40 tokens, 0 env hits
9. [https://tektonventures.com/news/signifyd](https://tektonventures.com/news/signifyd) — `en`, 32 tokens, 0 env hits
10. [https://tektonventures.com/news/signifyd-closes-205-million-funding-round-to-provide-commerce-protection-for-a-new-era-in-ecommerce](https://tektonventures.com/news/signifyd-closes-205-million-funding-round-to-provide-commerce-protection-for-a-new-era-in-ecommerce) — `en`, 44 tokens, 0 env hits
11. [https://tektonventures.com/news/grubmarket-introduces-the-grubassist-ai-cash-flow-analyst-to-revolutionize-financial-operations-for-food-wholesalers-and-distributors](https://tektonventures.com/news/grubmarket-introduces-the-grubassist-ai-cash-flow-analyst-to-revolutionize-financial-operations-for-food-wholesalers-and-distributors) — `en`, 46 tokens, 0 env hits
12. [https://tektonventures.com/news/grubmarket-has-acquired-good-eggs](https://tektonventures.com/news/grubmarket-has-acquired-good-eggs) — `en`, 22 tokens, 0 env hits
13. [https://tektonventures.com/news/grubmarket-raises-200-million-series-e-to-accelerate-profitable-growth-and-ipo-readiness](https://tektonventures.com/news/grubmarket-raises-200-million-series-e-to-accelerate-profitable-growth-and-ipo-readiness) — `en`, 38 tokens, 0 env hits
14. [https://tektonventures.com/news/flutterwave-ceo-gb-agboola-on-rebuilding-trust-and-strengthening-africas-payments-future](https://tektonventures.com/news/flutterwave-ceo-gb-agboola-on-rebuilding-trust-and-strengthening-africas-payments-future) — `en`, 38 tokens, 0 env hits
15. [https://tektonventures.com/news/african-roots-global-routes-the-vc-helping-startups-crack-the-new-code](https://tektonventures.com/news/african-roots-global-routes-the-vc-helping-startups-crack-the-new-code) — `en`, 36 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1
- `environmental` × 1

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
