# Word Count Report: https://www.ferd.no

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** no
- **languages_available:** nb, no, en (primary: `nb`)
- **translated:** 0
- **total_word_count:** 9,741
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `nb` → [https://ferd.no/](https://ferd.no/)
- `no` → [http://ferd.no](http://ferd.no)
- `en` → [http://ferd.no/en/](http://ferd.no/en/)

## Sources cited (pages crawled)

1. [https://ferd.no/](https://ferd.no/) — `no`, 578 tokens, 0 env hits
2. [https://ferd.no/impact-investeringer](https://ferd.no/impact-investeringer) — `no`, 960 tokens, 0 env hits
3. [https://ferd.no/impact-investing](https://ferd.no/impact-investing) — `no`, 669 tokens, 0 env hits
4. [https://ferd.no/baerekraft/hva-er-impact-investing](https://ferd.no/baerekraft/hva-er-impact-investing) — `no`, 492 tokens, 0 env hits
5. [https://ferd.no/impact-investing/hva-gjor-vi](https://ferd.no/impact-investing/hva-gjor-vi) — `no`, 669 tokens, 0 env hits
6. [https://ferd.no/impact-investing/vare-investeringer](https://ferd.no/impact-investing/vare-investeringer) — `no`, 2,023 tokens, 2 env hits — keywords: `energy`×2
7. [https://ferd.no/sosiale-entreprenorer/om-sosialt-entreprenorskap/impactpodden](https://ferd.no/sosiale-entreprenorer/om-sosialt-entreprenorskap/impactpodden) — `no`, 163 tokens, 0 env hits
8. [https://ferd.no/impact-investing/hvem-er-vi](https://ferd.no/impact-investing/hvem-er-vi) — `no`, 129 tokens, 0 env hits
9. [https://ferd.no/sosiale-entreprenorer/vare-investeringer/impact-startup-miljo-nettverk](https://ferd.no/sosiale-entreprenorer/vare-investeringer/impact-startup-miljo-nettverk) — `no`, 225 tokens, 0 env hits
10. [https://ferd.no/sosiale-entreprenorer/om-oss/vi-investerer-i-sosial-impact](https://ferd.no/sosiale-entreprenorer/om-oss/vi-investerer-i-sosial-impact) — `no`, 757 tokens, 0 env hits
11. [https://ferd.no/sosiale-entreprenorer/nettverk-for-impact-investorer](https://ferd.no/sosiale-entreprenorer/nettverk-for-impact-investorer) — `no`, 229 tokens, 0 env hits
12. [https://ferd.no/impact-investeringer-old](https://ferd.no/impact-investeringer-old) — `no`, 1,044 tokens, 2 env hits — keywords: `energy`×2
13. [https://ferd.no/hide-form-news-archive/impact-selskaper-pa-demoday](https://ferd.no/hide-form-news-archive/impact-selskaper-pa-demoday) — `no`, 662 tokens, 0 env hits
14. [https://ferd.no/ferdmagasinet/2025/utgave-4-2025/impact-rapport-for-2024](https://ferd.no/ferdmagasinet/2025/utgave-4-2025/impact-rapport-for-2024) — `no`, 800 tokens, 0 env hits
15. [https://ferd.no/sosiale-entreprenorer/ferds-pa-impact-scenen-under-obf-hvordan-aktivere-neste-generasjon](https://ferd.no/sosiale-entreprenorer/ferds-pa-impact-scenen-under-obf-hvordan-aktivere-neste-generasjon) — `no`, 341 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4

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
