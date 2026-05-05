# Word Count Report: https://rajahub.com.br

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** pt (primary: `pt`)
- **translated:** 0
- **total_word_count:** 9,514
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `pt` → [https://rajahub.com.br/](https://rajahub.com.br/)

## Sources cited (pages crawled)

1. [https://rajahub.com.br/](https://rajahub.com.br/) — `pt`, 307 tokens, 0 env hits
2. [https://rajahub.com.br/categorias/impact-investing](https://rajahub.com.br/categorias/impact-investing) — `pt`, 45 tokens, 0 env hits
3. [https://rajahub.com.br/blog](https://rajahub.com.br/blog) — `pt`, 471 tokens, 0 env hits
4. [https://rajahub.com.br/quero-investimento](https://rajahub.com.br/quero-investimento) — `pt`, 117 tokens, 0 env hits
5. [https://rajahub.com.br/raja-bizz](https://rajahub.com.br/raja-bizz) — `pt`, 296 tokens, 0 env hits
6. [https://rajahub.com.br/raja-inc](https://rajahub.com.br/raja-inc) — `pt`, 116 tokens, 0 env hits
7. [https://rajahub.com.br/index.php/quero-investimento](https://rajahub.com.br/index.php/quero-investimento) — `pt`, 117 tokens, 0 env hits
8. [https://rajahub.com.br/politica-de-privacidade](https://rajahub.com.br/politica-de-privacidade) — `pt`, 694 tokens, 0 env hits
9. [https://rajahub.com.br/raja-ventures](https://rajahub.com.br/raja-ventures) — `pt`, 1,933 tokens, 1 env hits — keywords: `preservar`×1
10. [https://rajahub.com.br/quer-investir](https://rajahub.com.br/quer-investir) — `pt`, 189 tokens, 0 env hits
11. [https://rajahub.com.br/politica-de-cookies](https://rajahub.com.br/politica-de-cookies) — `pt`, 354 tokens, 0 env hits
12. [https://rajahub.com.br/raja-vortex](https://rajahub.com.br/raja-vortex) — `pt`, 880 tokens, 0 env hits
13. [https://rajahub.com.br/corporate-venture-capital](https://rajahub.com.br/corporate-venture-capital) — `pt`, 1,574 tokens, 0 env hits
14. [https://rajahub.com.br/private-equity-e-venture-capital](https://rajahub.com.br/private-equity-e-venture-capital) — `pt`, 1,180 tokens, 0 env hits
15. [https://rajahub.com.br/early-stage-venture-capital](https://rajahub.com.br/early-stage-venture-capital) — `pt`, 1,241 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preservar` × 1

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
