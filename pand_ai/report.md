# Word Count Report: https://www.pand.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,532
- **env_word_count:** 5
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://www.pand.ai/](https://www.pand.ai/)

## Sources cited (pages crawled)

1. [https://pand.ai/](https://pand.ai/) — `en`, 234 tokens, 1 env hits — keywords: `natural`×1
2. [https://pand.ai/who-we-are](https://pand.ai/who-we-are) — `en`, 540 tokens, 0 env hits
3. [https://pand.ai/product](https://pand.ai/product) — `en`, 172 tokens, 0 env hits
4. [https://pand.ai/our-services](https://pand.ai/our-services) — `en`, 252 tokens, 0 env hits
5. [https://pand.ai/news-updates](https://pand.ai/news-updates) — `en`, 418 tokens, 1 env hits — keywords: `natural`×1
6. [https://pand.ai/gina-sg](https://pand.ai/gina-sg) — `en`, 201 tokens, 0 env hits
7. [https://pand.ai/post/how-one-state-agent-used-technology-to-overcome-operational-challenges-improve-business-productivity](https://pand.ai/post/how-one-state-agent-used-technology-to-overcome-operational-challenges-improve-business-productivity) — `en`, 199 tokens, 1 env hits — keywords: `environment`×1
8. [https://pand.ai/post/bangkok-bank-worked-with-pand-ai-to-develop-a-conversational-ai-engine-to-better-service-customers](https://pand.ai/post/bangkok-bank-worked-with-pand-ai-to-develop-a-conversational-ai-engine-to-better-service-customers) — `en`, 164 tokens, 1 env hits — keywords: `natural`×1
9. [https://pand.ai/news-updates/tags/customer-service](https://pand.ai/news-updates/tags/customer-service) — `en`, 222 tokens, 1 env hits — keywords: `natural`×1
10. [https://pand.ai/news-updates/tags/customer-service/page/2](https://pand.ai/news-updates/tags/customer-service/page/2) — `en`, 98 tokens, 0 env hits
11. [https://pand.ai/post/e27-4-made-in-singapore-chatbots-that-can-raise-your-company-s-productivity](https://pand.ai/post/e27-4-made-in-singapore-chatbots-that-can-raise-your-company-s-productivity) — `en`, 221 tokens, 0 env hits
12. [https://pand.ai/newsletter](https://pand.ai/newsletter) — `en`, 190 tokens, 0 env hits
13. [https://pand.ai/post/on-the-talent-hunt-ai-chatbots-for-staff-built-by-my-startup-help-us-work-smarter-and-attract-new-s](https://pand.ai/post/on-the-talent-hunt-ai-chatbots-for-staff-built-by-my-startup-help-us-work-smarter-and-attract-new-s) — `en`, 303 tokens, 0 env hits
14. [https://pand.ai/post/singlife-with-aviva-unveils-startup-assistance-programme](https://pand.ai/post/singlife-with-aviva-unveils-startup-assistance-programme) — `en`, 259 tokens, 0 env hits
15. [https://pand.ai/post/开发懂华语的聊天机器人-不仅提供咨询服务也懂争取客户](https://pand.ai/post/开发懂华语的聊天机器人-不仅提供咨询服务也懂争取客户) — `vi`, 59 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `environment` × 1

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
