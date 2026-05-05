# Word Count Report: https://indigo.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,683
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Sources cited (pages crawled)

1. [https://indigo.id/](https://indigo.id/) — `id`, 608 tokens, 0 env hits
2. [https://indigo.id/about-us](https://indigo.id/about-us) — `id`, 971 tokens, 0 env hits
3. [https://indigo.id/events/ecosystem-dialogue-how-startup-ecosystem-warm-up-the-industries-during-winter-tech-1717741346](https://indigo.id/events/ecosystem-dialogue-how-startup-ecosystem-warm-up-the-industries-during-winter-tech-1717741346) — `id`, 555 tokens, 0 env hits
4. [https://indigo.id/pre-startup](https://indigo.id/pre-startup) — `id`, 541 tokens, 0 env hits
5. [https://indigo.id/portofolios/nodeflux-1676968495](https://indigo.id/portofolios/nodeflux-1676968495) — `id`, 614 tokens, 0 env hits
6. [https://indigo.id/events/pier71-smart-port-challenge-roadshow-goes-to-indonesia-1718013499](https://indigo.id/events/pier71-smart-port-challenge-roadshow-goes-to-indonesia-1718013499) — `mixed`, 370 tokens, 0 env hits
7. [https://indigo.id/portofolios/goers-1670577928](https://indigo.id/portofolios/goers-1670577928) — `id`, 786 tokens, 0 env hits
8. [https://indigo.id/publications](https://indigo.id/publications) — `id`, 476 tokens, 0 env hits
9. [https://indigo.id/events](https://indigo.id/events) — `id`, 360 tokens, 0 env hits
10. [https://indigo.id/portofolios/verihubs-1670780094](https://indigo.id/portofolios/verihubs-1670780094) — `id`, 746 tokens, 0 env hits
11. [https://indigo.id/portofolios/run-system-1670576953](https://indigo.id/portofolios/run-system-1670576953) — `id`, 672 tokens, 0 env hits
12. [https://indigo.id/events/workshop-ai-asisten-ai-untuk-bisnis-1717741940](https://indigo.id/events/workshop-ai-asisten-ai-untuk-bisnis-1717741940) — `id`, 499 tokens, 0 env hits
13. [https://indigo.id/locations](https://indigo.id/locations) — `id`, 245 tokens, 0 env hits
14. [https://indigo.id/portofolios/privyid-1670580562](https://indigo.id/portofolios/privyid-1670580562) — `id`, 791 tokens, 0 env hits
15. [https://indigo.id/events/startup-clinic-optimasi-pengalaman-pelanggan-di-era-digital-dengan-qiscus-omnichannel-chat-1716271609](https://indigo.id/events/startup-clinic-optimasi-pengalaman-pelanggan-di-era-digital-dengan-qiscus-omnichannel-chat-1716271609) — `id`, 449 tokens, 0 env hits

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
