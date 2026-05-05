# Word Count Report: https://www.skybound.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,820
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://skybound.com/](https://skybound.com/)

## Sources cited (pages crawled)

1. [https://skybound.com/](https://skybound.com/) — `en`, 777 tokens, 0 env hits
2. [https://skybound.com/article/cobra-domination-skybound-image-hasbro-announce-all-new-silent-missions](https://skybound.com/article/cobra-domination-skybound-image-hasbro-announce-all-new-silent-missions) — `en`, 867 tokens, 0 env hits
3. [https://skybound.com/article/skybound-image-and-anonymous-content-announce-impact-winter-origins](https://skybound.com/article/skybound-image-and-anonymous-content-announce-impact-winter-origins) — `en`, 515 tokens, 0 env hits
4. [https://skybound.com/about-us](https://skybound.com/about-us) — `en`, 1,576 tokens, 0 env hits
5. [https://skybound.com/invincible](https://skybound.com/invincible) — `en`, 478 tokens, 0 env hits
6. [https://skybound.com/accessibility-statement](https://skybound.com/accessibility-statement) — `en`, 397 tokens, 0 env hits
7. [https://skybound.com/tv-movies](https://skybound.com/tv-movies) — `en`, 611 tokens, 0 env hits
8. [https://skybound.com/the-walking-dead/comics](https://skybound.com/the-walking-dead/comics) — `en`, 348 tokens, 0 env hits
9. [https://skybound.com/article/invincible-superhero-roleplaying-by-free-league-based-on-skybound](https://skybound.com/article/invincible-superhero-roleplaying-by-free-league-based-on-skybound) — `en`, 609 tokens, 0 env hits
10. [https://skybound.com/article/optimus-prime-and-duke-will-meet-for-the-first-time-in-g-i-joe](https://skybound.com/article/optimus-prime-and-duke-will-meet-for-the-first-time-in-g-i-joe) — `en`, 782 tokens, 0 env hits
11. [https://skybound.com/article/the-conjurings-michael-chaves-and-matthew-roberts-debut-corpse-knight-in-2026](https://skybound.com/article/the-conjurings-michael-chaves-and-matthew-roberts-debut-corpse-knight-in-2026) — `en`, 884 tokens, 0 env hits
12. [https://skybound.com/robert-kirkman](https://skybound.com/robert-kirkman) — `en`, 508 tokens, 0 env hits
13. [https://skybound.com/[object Object]](https://skybound.com/[object Object]) — `?`, 0 tokens, 0 env hits
14. [https://skybound.com/article/skybound-image-and-hasbro-announce-transformers-worst-bot-ever-book-two-by](https://skybound.com/article/skybound-image-and-hasbro-announce-transformers-worst-bot-ever-book-two-by) — `en`, 683 tokens, 0 env hits
15. [https://skybound.com/article/first-look-what-danger-awaits-battle-beast-in-prince-salakas-world-in](https://skybound.com/article/first-look-what-danger-awaits-battle-beast-in-prince-salakas-world-in) — `en`, 785 tokens, 0 env hits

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
