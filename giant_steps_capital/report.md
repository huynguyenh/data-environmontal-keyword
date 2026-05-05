# Word Count Report: https://www.gscap.com.br

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** pt (primary: `pt`)
- **translated:** 0
- **total_word_count:** 10,291
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `pt` → [https://gscap.com.br/](https://gscap.com.br/)

## Sources cited (pages crawled)

1. [https://gscap.com.br/](https://gscap.com.br/) — `pt`, 587 tokens, 0 env hits
2. [https://gscap.com.br/produtos/solutions](https://gscap.com.br/produtos/solutions) — `pt`, 521 tokens, 0 env hits
3. [https://gscap.com.br/solutions](https://gscap.com.br/solutions) — `pt`, 910 tokens, 0 env hits
4. [https://gscap.com.br/biblioteca](https://gscap.com.br/biblioteca) — `pt`, 1,868 tokens, 0 env hits
5. [https://gscap.com.br/puzzle](https://gscap.com.br/puzzle) — `pt`, 204 tokens, 0 env hits
6. [https://gscap.com.br/informacoes-complementares](https://gscap.com.br/informacoes-complementares) — `pt`, 167 tokens, 0 env hits
7. [https://gscap.com.br/produtos/renda-variavel](https://gscap.com.br/produtos/renda-variavel) — `pt`, 595 tokens, 0 env hits
8. [https://gscap.com.br/insights](https://gscap.com.br/insights) — `pt`, 2,082 tokens, 0 env hits
9. [https://gscap.com.br/quem-somos](https://gscap.com.br/quem-somos) — `pt`, 337 tokens, 0 env hits
10. [https://gscap.com.br/contato](https://gscap.com.br/contato) — `pt`, 226 tokens, 0 env hits
11. [https://gscap.com.br/produtos](https://gscap.com.br/produtos) — `pt`, 521 tokens, 0 env hits
12. [https://gscap.com.br/produtos/renda-fixa](https://gscap.com.br/produtos/renda-fixa) — `pt`, 570 tokens, 0 env hits
13. [https://gscap.com.br/produtos/credito-privado](https://gscap.com.br/produtos/credito-privado) — `pt`, 642 tokens, 0 env hits
14. [https://gscap.com.br/contato?assunto=Canal%20de%20Den%C3%BAncia](https://gscap.com.br/contato?assunto=Canal%20de%20Den%C3%BAncia) — `pt`, 226 tokens, 0 env hits
15. [https://gscap.com.br/carreiras](https://gscap.com.br/carreiras) — `pt`, 835 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
