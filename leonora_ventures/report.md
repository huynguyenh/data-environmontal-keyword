# Word Count Report: https://www.leonoraventures.com.br

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** pt (primary: `pt`)
- **translated:** 0
- **total_word_count:** 13,036
- **env_word_count:** 2
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `pt` → [https://leonoraventures.com.br/](https://leonoraventures.com.br/)

## Sources cited (pages crawled)

1. [https://leonoraventures.com.br/](https://leonoraventures.com.br/) — `pt`, 333 tokens, 0 env hits
2. [https://leonoraventures.com.br/home-2](https://leonoraventures.com.br/home-2) — `pt`, 333 tokens, 0 env hits
3. [https://leonoraventures.com.br/portfolio](https://leonoraventures.com.br/portfolio) — `pt`, 46 tokens, 0 env hits
4. [https://leonoraventures.com.br/bloglv](https://leonoraventures.com.br/bloglv) — `pt`, 331 tokens, 0 env hits
5. [https://leonoraventures.com.br/tese](https://leonoraventures.com.br/tese) — `pt`, 327 tokens, 0 env hits
6. [https://leonoraventures.com.br/politica_de_privacidade](https://leonoraventures.com.br/politica_de_privacidade) — `pt`, 5,226 tokens, 1 env hits — keywords: `preserva`×1
7. [https://leonoraventures.com.br/sobre_nos](https://leonoraventures.com.br/sobre_nos) — `pt`, 492 tokens, 0 env hits
8. [https://leonoraventures.com.br/cadastre_sua_startup](https://leonoraventures.com.br/cadastre_sua_startup) — `pt`, 315 tokens, 0 env hits
9. [https://leonoraventures.com.br/os-desafios-de-gerar-conteudo-de-valor](https://leonoraventures.com.br/os-desafios-de-gerar-conteudo-de-valor) — `pt`, 754 tokens, 0 env hits
10. [https://leonoraventures.com.br/dicas-para-se-ter-um-design-de-qualidade](https://leonoraventures.com.br/dicas-para-se-ter-um-design-de-qualidade) — `pt`, 654 tokens, 0 env hits
11. [https://leonoraventures.com.br/usabilidade-de-produto-como-ponto-crucial-e-estrategico-no-seu-negocio](https://leonoraventures.com.br/usabilidade-de-produto-como-ponto-crucial-e-estrategico-no-seu-negocio) — `pt`, 1,181 tokens, 1 env hits — keywords: `environments`×1
12. [https://leonoraventures.com.br/voce-sabe-qual-o-tamanho-do-seu-mercado-de-atuacao-entenda-como-calcular](https://leonoraventures.com.br/voce-sabe-qual-o-tamanho-do-seu-mercado-de-atuacao-entenda-como-calcular) — `pt`, 714 tokens, 0 env hits
13. [https://leonoraventures.com.br/da-ideia-a-execucao-o-papel-das-venture-builders-no-desenvolvimento-de-startups](https://leonoraventures.com.br/da-ideia-a-execucao-o-papel-das-venture-builders-no-desenvolvimento-de-startups) — `pt`, 602 tokens, 0 env hits
14. [https://leonoraventures.com.br/trafego-pago-descomplicado-e-eficiente](https://leonoraventures.com.br/trafego-pago-descomplicado-e-eficiente) — `pt`, 925 tokens, 0 env hits
15. [https://leonoraventures.com.br/desafios-de-uma-prospeccao-eficaz](https://leonoraventures.com.br/desafios-de-uma-prospeccao-eficaz) — `pt`, 803 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserva` × 1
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
