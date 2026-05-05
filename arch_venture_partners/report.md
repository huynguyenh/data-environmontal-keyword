# Word Count Report: https://www.archventure.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 176
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://archventure.com/](https://archventure.com/)

## Sources cited (pages crawled)

1. [https://archventure.com/](https://archventure.com/) — `mixed`, 4 tokens, 0 env hits
2. [https://archventure.com/about](https://archventure.com/about) — `mixed`, 4 tokens, 0 env hits
3. [https://archventure.com/five-arch-backed-companies-and-executives-named-to-fierce-50-list-of-those-making-a-significant-impact-in-the-biopharma-and-healthcare-industries](https://archventure.com/five-arch-backed-companies-and-executives-named-to-fierce-50-list-of-those-making-a-significant-impact-in-the-biopharma-and-healthcare-industries) — `en`, 25 tokens, 0 env hits
4. [https://archventure.com/strategic-partnerships](https://archventure.com/strategic-partnerships) — `en`, 5 tokens, 0 env hits
5. [https://archventure.com/portfolio](https://archventure.com/portfolio) — `mixed`, 4 tokens, 0 env hits
6. [https://archventure.com/team](https://archventure.com/team) — `de`, 4 tokens, 0 env hits
7. [https://archventure.com/news](https://archventure.com/news) — `en`, 4 tokens, 0 env hits
8. [https://archventure.com/former-receptos-executives-launch-gossamer-bio-inc-new-biopharma-company-focused-discovering-developing-pipeline-novel-differentiated-drug-candidates](https://archventure.com/former-receptos-executives-launch-gossamer-bio-inc-new-biopharma-company-focused-discovering-developing-pipeline-novel-differentiated-drug-candidates) — `en`, 27 tokens, 0 env hits
9. [https://archventure.com/arbor-biotechnologies-discovers-new-crispr-system-utilizing-discovery-platform](https://archventure.com/arbor-biotechnologies-discovers-new-crispr-system-utilizing-discovery-platform) — `en`, 13 tokens, 0 env hits
10. [https://archventure.com/unity-biotechnology-inc-completes-55-million-series-c-financing](https://archventure.com/unity-biotechnology-inc-completes-55-million-series-c-financing) — `en`, 12 tokens, 0 env hits
11. [https://archventure.com/unity-biotechnology-inc-announces-closing-of-initial-public-offering](https://archventure.com/unity-biotechnology-inc-announces-closing-of-initial-public-offering) — `en`, 12 tokens, 0 env hits
12. [https://archventure.com/twist-bioscience-ipo-hauls-in-70m-for-dna-synthesis-technology](https://archventure.com/twist-bioscience-ipo-hauls-in-70m-for-dna-synthesis-technology) — `en`, 13 tokens, 0 env hits
13. [https://archventure.com/sana-biotechnology-launches-focusing-on-engineering-cells-to-create-a-new-class-of-medicines](https://archventure.com/sana-biotechnology-launches-focusing-on-engineering-cells-to-create-a-new-class-of-medicines) — `en`, 17 tokens, 0 env hits
14. [https://archventure.com/vir-biotechnology-announces-pricing-of-initial-public-offering](https://archventure.com/vir-biotechnology-announces-pricing-of-initial-public-offering) — `en`, 11 tokens, 0 env hits
15. [https://archventure.com/arch-venture-partners-announces-1-46-billion-raised-in-two-new-funds-to-invest-in-transformative-biotechnology-companies](https://archventure.com/arch-venture-partners-announces-1-46-billion-raised-in-two-new-funds-to-invest-in-transformative-biotechnology-companies) — `en`, 21 tokens, 0 env hits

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
