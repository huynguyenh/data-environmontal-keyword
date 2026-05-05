# Word Count Report: https://www.startupsg.gov.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 90
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://startupsg.gov.sg/](https://startupsg.gov.sg/)

## Sources cited (pages crawled)

1. [https://startupsg.gov.sg/](https://startupsg.gov.sg/) — `en`, 6 tokens, 0 env hits
2. [https://startupsg.gov.sg/about](https://startupsg.gov.sg/about) — `en`, 6 tokens, 0 env hits
3. [https://startupsg.gov.sg/events/10552/virtual-roadshow-rise-global-accelerator-program-x-enterprisesg](https://startupsg.gov.sg/events/10552/virtual-roadshow-rise-global-accelerator-program-x-enterprisesg) — `en`, 6 tokens, 0 env hits
4. [https://startupsg.gov.sg/events/10674/a-fireside-chat-the-future-of-agrifoodtech-in-a-post-pandemic-environment](https://startupsg.gov.sg/events/10674/a-fireside-chat-the-future-of-agrifoodtech-in-a-post-pandemic-environment) — `en`, 6 tokens, 0 env hits
5. [https://startupsg.gov.sg/events/11921/be-sparks-ibew2020-building-the-built-environment-tech-ecosystem](https://startupsg.gov.sg/events/11921/be-sparks-ibew2020-building-the-built-environment-tech-ecosystem) — `en`, 6 tokens, 0 env hits
6. [https://startupsg.gov.sg/events/13118/plan-ai-building-sustainable-cities-with-technology-and-design](https://startupsg.gov.sg/events/13118/plan-ai-building-sustainable-cities-with-technology-and-design) — `en`, 6 tokens, 0 env hits
7. [https://startupsg.gov.sg/events/14148/sustainability-open-innovation-challenge-2020](https://startupsg.gov.sg/events/14148/sustainability-open-innovation-challenge-2020) — `en`, 6 tokens, 0 env hits
8. [https://startupsg.gov.sg/events/14608/deal-friday-built-environment](https://startupsg.gov.sg/events/14608/deal-friday-built-environment) — `en`, 6 tokens, 0 env hits
9. [https://startupsg.gov.sg/events/15294/deal-fridays-sustainable-energy-water-environment](https://startupsg.gov.sg/events/15294/deal-fridays-sustainable-energy-water-environment) — `en`, 6 tokens, 0 env hits
10. [https://startupsg.gov.sg/events/15314/digital-transformation-exchange-sustainability](https://startupsg.gov.sg/events/15314/digital-transformation-exchange-sustainability) — `en`, 6 tokens, 0 env hits
11. [https://startupsg.gov.sg/events/26174/grow-impact-accelerator-2021-virtual-demo-day](https://startupsg.gov.sg/events/26174/grow-impact-accelerator-2021-virtual-demo-day) — `en`, 6 tokens, 0 env hits
12. [https://startupsg.gov.sg/events/27994/eureka-clusters-sustainability-call](https://startupsg.gov.sg/events/27994/eureka-clusters-sustainability-call) — `en`, 6 tokens, 0 env hits
13. [https://startupsg.gov.sg/events/28016/eureka-clusters-sustainability-call-information-webinar](https://startupsg.gov.sg/events/28016/eureka-clusters-sustainability-call-information-webinar) — `en`, 6 tokens, 0 env hits
14. [https://startupsg.gov.sg/events/28025/apac-women-in-sustainability-tech](https://startupsg.gov.sg/events/28025/apac-women-in-sustainability-tech) — `en`, 6 tokens, 0 env hits
15. [https://startupsg.gov.sg/events/28049/eureka-clusters-sustainability-call-brokerage-event](https://startupsg.gov.sg/events/28049/eureka-clusters-sustainability-call-brokerage-event) — `en`, 6 tokens, 0 env hits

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
