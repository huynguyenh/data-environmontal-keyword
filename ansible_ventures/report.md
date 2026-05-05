# Word Count Report: https://www.ansibleinv.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 8
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,478
- **env_word_count:** 1
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://ansibleinv.com/](https://ansibleinv.com/)

## Sources cited (pages crawled)

1. [https://ansibleinv.com/](https://ansibleinv.com/) — `en`, 308 tokens, 0 env hits
2. [https://ansibleinv.com/about-us](https://ansibleinv.com/about-us) — `en`, 143 tokens, 0 env hits
3. [https://ansibleinv.com/Thoracique-UPTIVO-Belt-D-Double-Transmission-Bluetooth-Pour-401977](https://ansibleinv.com/Thoracique-UPTIVO-Belt-D-Double-Transmission-Bluetooth-Pour-401977) — `?`, 0 tokens, 0 env hits
4. [https://ansibleinv.com/6000-2Z-10x26x8-Mm-DIN-625-Pour-Transmissions-Et-Moteurs-683442](https://ansibleinv.com/6000-2Z-10x26x8-Mm-DIN-625-Pour-Transmissions-Et-Moteurs-683442) — `?`, 0 tokens, 0 env hits
5. [https://ansibleinv.com/my-account](https://ansibleinv.com/my-account) — `en`, 13 tokens, 0 env hits
6. [https://ansibleinv.com/2023/11/21/stagflation-risk-is-spreading-globally](https://ansibleinv.com/2023/11/21/stagflation-risk-is-spreading-globally) — `en`, 265 tokens, 0 env hits
7. [https://ansibleinv.com/insight-robotics-software](https://ansibleinv.com/insight-robotics-software) — `en`, 247 tokens, 0 env hits
8. [https://ansibleinv.com/blog](https://ansibleinv.com/blog) — `en`, 47 tokens, 0 env hits
9. [https://ansibleinv.com/keehang-software](https://ansibleinv.com/keehang-software) — `en`, 36 tokens, 0 env hits
10. [https://ansibleinv.com/dji-drones](https://ansibleinv.com/dji-drones) — `en`, 419 tokens, 1 env hits — keywords: `environments`×1
11. [https://ansibleinv.com/Pok-Ball-De-The-Wand-Company-Version-Beast-Ball-Avec-557472](https://ansibleinv.com/Pok-Ball-De-The-Wand-Company-Version-Beast-Ball-Avec-557472) — `?`, 0 tokens, 0 env hits
12. [https://ansibleinv.com/Service-D-039-assiettes-18-Pi-ces-Baroni-Home-Porcelaine-De-1116885](https://ansibleinv.com/Service-D-039-assiettes-18-Pi-ces-Baroni-Home-Porcelaine-De-1116885) — `?`, 0 tokens, 0 env hits
13. [https://ansibleinv.com/R-troviseurs-Moto-Pour-Vespa-Primavera-Embout-Guidon-Argent-972251](https://ansibleinv.com/R-troviseurs-Moto-Pour-Vespa-Primavera-Embout-Guidon-Argent-972251) — `?`, 0 tokens, 0 env hits
14. [https://ansibleinv.com/Fenix-6-7-Epix-2-Forerunner-945-955-965-Instinct-2-1031939](https://ansibleinv.com/Fenix-6-7-Epix-2-Forerunner-945-955-965-Instinct-2-1031939) — `?`, 0 tokens, 0 env hits
15. [https://ansibleinv.com/Pour-Bateau-Support-Sur-Rail-Inox-560-Mm-Facile-345092](https://ansibleinv.com/Pour-Bateau-Support-Sur-Rail-Inox-560-Mm-Facile-345092) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
