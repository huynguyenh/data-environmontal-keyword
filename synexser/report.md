# Word Count Report: https://www.synexser.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,715
- **env_word_count:** 31
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://synexser.com/](https://synexser.com/)

## Sources cited (pages crawled)

1. [https://synexser.com/](https://synexser.com/) — `en`, 1,290 tokens, 5 env hits — keywords: `sustainable`×3, `fertilization`×1, `environmental`×1
2. [https://synexser.com/empowering-futures-the-impact-of-the-dirox-scholarship-fund](https://synexser.com/empowering-futures-the-impact-of-the-dirox-scholarship-fund) — `en`, 688 tokens, 0 env hits
3. [https://synexser.com/cdn-cgi/l/email-protection](https://synexser.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
4. [https://synexser.com/news](https://synexser.com/news) — `en`, 394 tokens, 0 env hits
5. [https://synexser.com/policy](https://synexser.com/policy) — `?`, 0 tokens, 0 env hits
6. [https://synexser.com/discover-europe-techs-state-in-2024-2025](https://synexser.com/discover-europe-techs-state-in-2024-2025) — `en`, 1,632 tokens, 9 env hits — keywords: `sustainability`×5, `climate`×2, `environment`×1, `energy`×1
7. [https://synexser.com/dirox-announces-new-group-ceo-olivier-hertu](https://synexser.com/dirox-announces-new-group-ceo-olivier-hertu) — `en`, 744 tokens, 1 env hits — keywords: `natural`×1
8. [https://synexser.com/dirox-unveils-memkeep-a-strategic-entry-into-googles-gemini-api-developer-competition](https://synexser.com/dirox-unveils-memkeep-a-strategic-entry-into-googles-gemini-api-developer-competition) — `en`, 858 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://synexser.com/charity](https://synexser.com/charity) — `en`, 293 tokens, 0 env hits
10. [https://synexser.com/2025/01/20](https://synexser.com/2025/01/20) — `en`, 1,290 tokens, 5 env hits — keywords: `sustainable`×3, `fertilization`×1, `environmental`×1
11. [https://synexser.com/synexser-news](https://synexser.com/synexser-news) — `en`, 351 tokens, 0 env hits
12. [https://synexser.com/2025/02/12](https://synexser.com/2025/02/12) — `en`, 1,290 tokens, 5 env hits — keywords: `sustainable`×3, `fertilization`×1, `environmental`×1
13. [https://synexser.com/2024/08/28](https://synexser.com/2024/08/28) — `en`, 1,290 tokens, 5 env hits — keywords: `sustainable`×3, `fertilization`×1, `environmental`×1
14. [https://synexser.com/health](https://synexser.com/health) — `en`, 296 tokens, 0 env hits
15. [https://synexser.com/it-and-software-development](https://synexser.com/it-and-software-development) — `en`, 299 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 13
- `sustainability` × 5
- `fertilization` × 4
- `environmental` × 4
- `climate` × 2
- `environment` × 1
- `energy` × 1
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
