# Word Count Report: https://climbercapital.in

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,385
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Sources cited (pages crawled)

1. [https://climbercapital.in/](https://climbercapital.in/) — `en`, 530 tokens, 0 env hits
2. [https://climbercapital.in/about](https://climbercapital.in/about) — `en`, 719 tokens, 0 env hits
3. [https://climbercapital.in/portfolio](https://climbercapital.in/portfolio) — `en`, 881 tokens, 0 env hits
4. [https://climbercapital.in/success-stories](https://climbercapital.in/success-stories) — `en`, 1,016 tokens, 0 env hits
5. [https://climbercapital.in/blog](https://climbercapital.in/blog) — `en`, 321 tokens, 0 env hits
6. [https://climbercapital.in/licensing](https://climbercapital.in/licensing) — `en`, 67 tokens, 0 env hits
7. [https://climbercapital.in/styleguide](https://climbercapital.in/styleguide) — `en`, 113 tokens, 0 env hits
8. [https://climbercapital.in/404](https://climbercapital.in/404) — `?`, 0 tokens, 0 env hits
9. [https://climbercapital.in/test](https://climbercapital.in/test) — `en`, 43 tokens, 0 env hits
10. [https://climbercapital.in/blog/things-to-look-for-when-comparing-branding-alternatives](https://climbercapital.in/blog/things-to-look-for-when-comparing-branding-alternatives) — `en`, 609 tokens, 0 env hits
11. [https://climbercapital.in/blog/5-stand-out-features-of-branding-you-should-know](https://climbercapital.in/blog/5-stand-out-features-of-branding-you-should-know) — `en`, 608 tokens, 0 env hits
12. [https://climbercapital.in/blog/branding-what-real-customers-have-to-say](https://climbercapital.in/blog/branding-what-real-customers-have-to-say) — `en`, 608 tokens, 0 env hits
13. [https://climbercapital.in/blog/branding-pros-and-cons-they-don-t-tell-you](https://climbercapital.in/blog/branding-pros-and-cons-they-don-t-tell-you) — `en`, 622 tokens, 0 env hits
14. [https://climbercapital.in/blog/how-to-spot-the-best-branding-for-you-signs-and-features](https://climbercapital.in/blog/how-to-spot-the-best-branding-for-you-signs-and-features) — `en`, 629 tokens, 0 env hits
15. [https://climbercapital.in/blog/how-much-should-i-spend-on-branding](https://climbercapital.in/blog/how-much-should-i-spend-on-branding) — `en`, 619 tokens, 0 env hits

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
