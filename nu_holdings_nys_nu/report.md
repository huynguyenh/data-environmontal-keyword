# Word Count Report: https://www.nubank.com.br

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** pt (primary: `pt`)
- **translated:** 0
- **total_word_count:** 19,928
- **env_word_count:** 4
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `pt` → [https://nubank.com.br/](https://nubank.com.br/)

## Sources cited (pages crawled)

1. [https://nubank.com.br/](https://nubank.com.br/) — `pt`, 457 tokens, 0 env hits
2. [https://nubank.com.br/etica-compliance-esg](https://nubank.com.br/etica-compliance-esg) — `pt`, 1,424 tokens, 0 env hits
3. [https://nubank.com.br/transparencia/espolio](https://nubank.com.br/transparencia/espolio) — `pt`, 470 tokens, 0 env hits
4. [https://nubank.com.br/transparencia/cessao-creditos-desenrola](https://nubank.com.br/transparencia/cessao-creditos-desenrola) — `pt`, 412 tokens, 0 env hits
5. [https://nubank.com.br/scr](https://nubank.com.br/scr) — `pt`, 1,903 tokens, 0 env hits
6. [https://nubank.com.br/fornecedores](https://nubank.com.br/fornecedores) — `pt`, 944 tokens, 1 env hits — keywords: `emitir`×1
7. [https://nubank.com.br/programa-pld-cftp](https://nubank.com.br/programa-pld-cftp) — `pt`, 350 tokens, 0 env hits
8. [https://nubank.com.br/empresas](https://nubank.com.br/empresas) — `pt`, 790 tokens, 0 env hits
9. [https://nubank.com.br/ajuda-e-seguranca](https://nubank.com.br/ajuda-e-seguranca) — `pt`, 2,015 tokens, 0 env hits
10. [https://nubank.com.br/transparencia/relatorios-financeiros](https://nubank.com.br/transparencia/relatorios-financeiros) — `pt`, 667 tokens, 0 env hits
11. [https://nubank.com.br/transparencia/politicas-de-privacidade-e-seguranca/politica-de-privacidade](https://nubank.com.br/transparencia/politicas-de-privacidade-e-seguranca/politica-de-privacidade) — `pt`, 6,828 tokens, 2 env hits — keywords: `preserva`×1, `preservar`×1
12. [https://nubank.com.br/ultravioleta](https://nubank.com.br/ultravioleta) — `pt`, 1,055 tokens, 0 env hits
13. [https://nubank.com.br/ajuda-e-seguranca/contato](https://nubank.com.br/ajuda-e-seguranca/contato) — `pt`, 599 tokens, 0 env hits
14. [https://nubank.com.br/sobre-investimentos](https://nubank.com.br/sobre-investimentos) — `pt`, 222 tokens, 0 env hits
15. [https://nubank.com.br/transparencia/politicas-de-privacidade-e-seguranca/politica-de-seguranca](https://nubank.com.br/transparencia/politicas-de-privacidade-e-seguranca/politica-de-seguranca) — `pt`, 1,792 tokens, 1 env hits — keywords: `preservando`×1

## Env-word breakdown (matched, in original language)

- `emitir` × 1
- `preserva` × 1
- `preservar` × 1
- `preservando` × 1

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
