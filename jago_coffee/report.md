# Word Count Report: https://www.jagocoffee.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 9,351
- **env_word_count:** 23
- **env_orientation_raw:** 0.25%

## Sources cited (pages crawled)

1. [https://jagocoffee.com/](https://jagocoffee.com/) — `en`, 1,705 tokens, 6 env hits — keywords: `energy`×5, `pollution-free`×1
2. [https://jagocoffee.com/about-us](https://jagocoffee.com/about-us) — `en`, 379 tokens, 0 env hits
3. [https://jagocoffee.com/story/japanese-ube-cendol-sentuhan-tradisional-yang-istimewa-dari-jago](https://jagocoffee.com/story/japanese-ube-cendol-sentuhan-tradisional-yang-istimewa-dari-jago) — `id`, 423 tokens, 2 env hits — keywords: `energy`×2
4. [https://jagocoffee.com/jagoan](https://jagocoffee.com/jagoan) — `id`, 175 tokens, 0 env hits
5. [https://jagocoffee.com/story/kenalan-dengan-mont-blanc-shake-ala-jago](https://jagocoffee.com/story/kenalan-dengan-mont-blanc-shake-ala-jago) — `id`, 407 tokens, 3 env hits — keywords: `energy`×3
6. [https://jagocoffee.com/story/kartini-masa-kini-cerita-april-dan-ruang-untuk-bertumbuh](https://jagocoffee.com/story/kartini-masa-kini-cerita-april-dan-ruang-untuk-bertumbuh) — `id`, 483 tokens, 0 env hits
7. [https://jagocoffee.com/menu](https://jagocoffee.com/menu) — `en`, 599 tokens, 1 env hits — keywords: `natural`×1
8. [https://jagocoffee.com/blog](https://jagocoffee.com/blog) — `id`, 762 tokens, 1 env hits — keywords: `energy`×1
9. [https://jagocoffee.com/how-it-works](https://jagocoffee.com/how-it-works) — `en`, 2,099 tokens, 8 env hits — keywords: `energy`×8
10. [https://jagocoffee.com/archive/thedrip](https://jagocoffee.com/archive/thedrip) — `?`, 0 tokens, 0 env hits
11. [https://jagocoffee.com/story/semua-bisa-jadi-juara](https://jagocoffee.com/story/semua-bisa-jadi-juara) — `id`, 484 tokens, 0 env hits
12. [https://jagocoffee.com/story/milk-chocolate-cookie-manisnya-liburan-dalam-satu-cup](https://jagocoffee.com/story/milk-chocolate-cookie-manisnya-liburan-dalam-satu-cup) — `id`, 445 tokens, 2 env hits — keywords: `energy`×2
13. [https://jagocoffee.com/story/jago-bubble-tea-bikin-kenangan-manis-balik-lagi](https://jagocoffee.com/story/jago-bubble-tea-bikin-kenangan-manis-balik-lagi) — `id`, 436 tokens, 0 env hits
14. [https://jagocoffee.com/story/kibarkan-semangat-besar-dari-gang-kecil-bersama-jago-coffee](https://jagocoffee.com/story/kibarkan-semangat-besar-dari-gang-kecil-bersama-jago-coffee) — `id`, 554 tokens, 0 env hits
15. [https://jagocoffee.com/story/yang-baru-dari-jago-100-arabika-100-kopi-asli](https://jagocoffee.com/story/yang-baru-dari-jago-100-arabika-100-kopi-asli) — `id`, 400 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 21
- `pollution-free` × 1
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
