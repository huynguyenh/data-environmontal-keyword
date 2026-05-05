# Word Count Report: https://www.reinventure.com.au

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,903
- **env_word_count:** 5
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://reinventure.com.au/](https://reinventure.com.au/)

## Sources cited (pages crawled)

1. [https://reinventure.com.au/](https://reinventure.com.au/) — `en`, 269 tokens, 0 env hits
2. [https://reinventure.com.au/approach](https://reinventure.com.au/approach) — `en`, 546 tokens, 0 env hits
3. [https://reinventure.com.au/team](https://reinventure.com.au/team) — `en`, 57 tokens, 0 env hits
4. [https://reinventure.com.au/pitch](https://reinventure.com.au/pitch) — `en`, 181 tokens, 0 env hits
5. [https://reinventure.com.au/portfolio-listing](https://reinventure.com.au/portfolio-listing) — `en`, 54 tokens, 0 env hits
6. [https://reinventure.com.au/start-ups-must-stare-into-boardroom-battle](https://reinventure.com.au/start-ups-must-stare-into-boardroom-battle) — `en`, 226 tokens, 0 env hits
7. [https://reinventure.com.au/job-interviews-by-an-ai-bot-theres-a-curious-thing](https://reinventure.com.au/job-interviews-by-an-ai-bot-theres-a-curious-thing) — `en`, 184 tokens, 1 env hits — keywords: `natural`×1
8. [https://reinventure.com.au/a-guide-to-saas-metrics](https://reinventure.com.au/a-guide-to-saas-metrics) — `en`, 39 tokens, 0 env hits
9. [https://reinventure.com.au/opps](https://reinventure.com.au/opps) — `en`, 55 tokens, 0 env hits
10. [https://reinventure.com.au/blog](https://reinventure.com.au/blog) — `en`, 419 tokens, 0 env hits
11. [https://reinventure.com.au/community](https://reinventure.com.au/community) — `en`, 610 tokens, 3 env hits — keywords: `environment`×3
12. [https://reinventure.com.au/the-hollowing-out-of-financial-services](https://reinventure.com.au/the-hollowing-out-of-financial-services) — `en`, 1,133 tokens, 0 env hits
13. [https://reinventure.com.au/getting-board-npp-new-payments-platform-means-consumers-corporates-startup-community](https://reinventure.com.au/getting-board-npp-new-payments-platform-means-consumers-corporates-startup-community) — `en`, 881 tokens, 0 env hits
14. [https://reinventure.com.au/reinventures-portfolio-company-assembly-payments-receives-further-backing-from-westpac-group](https://reinventure.com.au/reinventures-portfolio-company-assembly-payments-receives-further-backing-from-westpac-group) — `en`, 229 tokens, 1 env hits — keywords: `wasted`×1
15. [https://reinventure.com.au/reinventure-platform](https://reinventure.com.au/reinventure-platform) — `en`, 20 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `natural` × 1
- `wasted` × 1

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
