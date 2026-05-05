# Word Count Report: https://easyport.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 8
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,910
- **env_word_count:** 1
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://easyport.co/](https://easyport.co/)

## Sources cited (pages crawled)

1. [https://easyport.co/](https://easyport.co/) — `en`, 189 tokens, 0 env hits
2. [https://easyport.co/blog](https://easyport.co/blog) — `en`, 194 tokens, 0 env hits
3. [https://easyport.co/cdn-cgi/l/email-protection](https://easyport.co/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
4. [https://easyport.co/easyport-partners-with-atdag-canberra-to-empower-indonesian-exporters-with-ai-driven-solutions](https://easyport.co/easyport-partners-with-atdag-canberra-to-empower-indonesian-exporters-with-ai-driven-solutions) — `en`, 321 tokens, 0 env hits
5. [https://easyport.co/easyport-enhances-trade-document-security-through-partnership-with-mekari-sign](https://easyport.co/easyport-enhances-trade-document-security-through-partnership-with-mekari-sign) — `en`, 268 tokens, 0 env hits
6. [https://easyport.co/easyport-and-atdag-canberra-announce-the-soft-launch-of-ai-powered-chatbot-for-indonesian-exporters](https://easyport.co/easyport-and-atdag-canberra-announce-the-soft-launch-of-ai-powered-chatbot-for-indonesian-exporters) — `en`, 325 tokens, 1 env hits — keywords: `natural`×1
7. [https://easyport.co/easyport-joins-nvidia-inception-program-to-advance-ai-innovation-in-freight-forwarding](https://easyport.co/easyport-joins-nvidia-inception-program-to-advance-ai-innovation-in-freight-forwarding) — `en`, 250 tokens, 0 env hits
8. [https://easyport.co/easyport-secures-125k-pre-seed-funding-from-antler-to-accelerate-cross-border-logistics-innovation](https://easyport.co/easyport-secures-125k-pre-seed-funding-from-antler-to-accelerate-cross-border-logistics-innovation) — `en`, 280 tokens, 0 env hits
9. [https://easyport.co/category/news](https://easyport.co/category/news) — `en`, 83 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1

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
