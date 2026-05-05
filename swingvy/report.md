# Word Count Report: https://www.swingvy.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,535
- **env_word_count:** 8
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://www.swingvy.com/my/home](https://www.swingvy.com/my/home)
- `zh` → [https://www.swingvy.com/tw/home](https://www.swingvy.com/tw/home)

## Sources cited (pages crawled)

1. [https://swingvy.com/](https://swingvy.com/) — `en`, 1,329 tokens, 1 env hits — keywords: `environments`×1
2. [https://swingvy.com/sg/company/about-us](https://swingvy.com/sg/company/about-us) — `en`, 314 tokens, 0 env hits
3. [https://swingvy.com/my/company/about-us](https://swingvy.com/my/company/about-us) — `en`, 282 tokens, 0 env hits
4. [https://swingvy.com/tw/company/about-us](https://swingvy.com/tw/company/about-us) — `ko`, 42 tokens, 0 env hits
5. [https://swingvy.com/blog-my/mco-2-0-heres-what-employers-need-to-know-about-working](https://swingvy.com/blog-my/mco-2-0-heres-what-employers-need-to-know-about-working) — `en`, 974 tokens, 0 env hits
6. [https://swingvy.com/blog-my/key-highlights-everything-msia-smes-need-to-know-about-permai-assistance-package](https://swingvy.com/blog-my/key-highlights-everything-msia-smes-need-to-know-about-permai-assistance-package) — `en`, 512 tokens, 0 env hits
7. [https://swingvy.com/blog-sg/how-technology-helps-special-olympics-asia-pacific-make-an-impact](https://swingvy.com/blog-sg/how-technology-helps-special-olympics-asia-pacific-make-an-impact) — `en`, 2,489 tokens, 2 env hits — keywords: `environment`×2
8. [https://swingvy.com/blog-sg/the-business-impact-of-shifting-to-cloud-based-software](https://swingvy.com/blog-sg/the-business-impact-of-shifting-to-cloud-based-software) — `en`, 1,038 tokens, 4 env hits — keywords: `environments`×4
9. [https://swingvy.com/sg/products/hr-hub](https://swingvy.com/sg/products/hr-hub) — `en`, 1,227 tokens, 0 env hits
10. [https://swingvy.com/sg/products/mobile](https://swingvy.com/sg/products/mobile) — `en`, 1,238 tokens, 0 env hits
11. [https://swingvy.com/sg/products/claims](https://swingvy.com/sg/products/claims) — `en`, 1,276 tokens, 1 env hits — keywords: `environments`×1
12. [https://swingvy.com/sg/products/hr-hub-old](https://swingvy.com/sg/products/hr-hub-old) — `?`, 0 tokens, 0 env hits
13. [https://swingvy.com/sg/service/recruiting](https://swingvy.com/sg/service/recruiting) — `en`, 704 tokens, 0 env hits
14. [https://swingvy.com/sg/company/press](https://swingvy.com/sg/company/press) — `en`, 536 tokens, 0 env hits
15. [https://swingvy.com/sg/products/insights](https://swingvy.com/sg/products/insights) — `en`, 574 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 6
- `environment` × 2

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
