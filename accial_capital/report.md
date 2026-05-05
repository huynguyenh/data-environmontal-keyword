# Word Count Report: https://www.accialcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** es (primary: `es`)
- **translated:** 0
- **total_word_count:** 13,745
- **env_word_count:** 18
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `es` → [https://accialcapital.com/](https://accialcapital.com/)

## Sources cited (pages crawled)

1. [https://accialcapital.com/](https://accialcapital.com/) — `en`, 539 tokens, 0 env hits
2. [https://accialcapital.com/accial-and-calvert-impact-working-together-to-make-a-difference](https://accialcapital.com/accial-and-calvert-impact-working-together-to-make-a-difference) — `en`, 487 tokens, 2 env hits — keywords: `sustainable`×1, `climate`×1
3. [https://accialcapital.com/impactassets-celebrates-15-years-of-the-ia-50-highlighting-the-evolution-and-ongoing-growth-of-impact-investing](https://accialcapital.com/impactassets-celebrates-15-years-of-the-ia-50-highlighting-the-evolution-and-ongoing-growth-of-impact-investing) — `en`, 1,688 tokens, 5 env hits — keywords: `environmental`×2, `sustainable`×2, `energy`×1
4. [https://accialcapital.com/the-overlooked-s-in-esg-a-call-to-investors-to-prioritize-financial-inclusion](https://accialcapital.com/the-overlooked-s-in-esg-a-call-to-investors-to-prioritize-financial-inclusion) — `en`, 955 tokens, 8 env hits — keywords: `environmental`×3, `sustainable`×2, `climate`×2, `energy`×1
5. [https://accialcapital.com/our-impact](https://accialcapital.com/our-impact) — `en`, 585 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://accialcapital.com/about-us](https://accialcapital.com/about-us) — `en`, 310 tokens, 0 env hits
7. [https://accialcapital.com/accial-capital-launches-2024-impact-report](https://accialcapital.com/accial-capital-launches-2024-impact-report) — `en`, 477 tokens, 0 env hits
8. [https://accialcapital.com/skandia-impacto-managed-by-accial-capital-ranked-as-1-impact-fund-in-colombia](https://accialcapital.com/skandia-impacto-managed-by-accial-capital-ranked-as-1-impact-fund-in-colombia) — `en`, 550 tokens, 0 env hits
9. [https://accialcapital.com/finmaq-obtiene-us29-millones-para-financiar-la-compra-de-maquinaria-productiva](https://accialcapital.com/finmaq-obtiene-us29-millones-para-financiar-la-compra-de-maquinaria-productiva) — `es`, 1,052 tokens, 0 env hits
10. [https://accialcapital.com/vexi-raises-24m-to-revolutionize-financial-services-in-mexico](https://accialcapital.com/vexi-raises-24m-to-revolutionize-financial-services-in-mexico) — `en`, 591 tokens, 0 env hits
11. [https://accialcapital.com/our-technology](https://accialcapital.com/our-technology) — `en`, 155 tokens, 0 env hits
12. [https://accialcapital.com/our-team](https://accialcapital.com/our-team) — `en`, 3,653 tokens, 2 env hits — keywords: `sustainable`×1, `climate`×1
13. [https://accialcapital.com/news-tittle-3](https://accialcapital.com/news-tittle-3) — `en`, 906 tokens, 0 env hits
14. [https://accialcapital.com/news-tittle-2](https://accialcapital.com/news-tittle-2) — `es`, 920 tokens, 0 env hits
15. [https://accialcapital.com/news-tittle-7](https://accialcapital.com/news-tittle-7) — `en`, 877 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environmental` × 5
- `climate` × 4
- `energy` × 2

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
