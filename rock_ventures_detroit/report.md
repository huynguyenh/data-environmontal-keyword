# Word Count Report: https://www.rock.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,633
- **env_word_count:** 20
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://rock.com/](https://rock.com/)

## Sources cited (pages crawled)

1. [https://rock.com/](https://rock.com/) — `en`, 296 tokens, 0 env hits
2. [https://rock.com/our-impact](https://rock.com/our-impact) — `en`, 309 tokens, 0 env hits
3. [https://rock.com/rock-family-of-companies](https://rock.com/rock-family-of-companies) — `en`, 3,098 tokens, 4 env hits — keywords: `rechargeable`×1, `solar`×1, `environment`×1, `sustainability`×1
4. [https://rock.com/connect-with-rock](https://rock.com/connect-with-rock) — `en`, 55 tokens, 0 env hits
5. [https://rock.com/story](https://rock.com/story) — `en`, 737 tokens, 0 env hits
6. [https://rock.com/blog](https://rock.com/blog) — `en`, 291 tokens, 0 env hits
7. [https://rock.com/blog/for-more-than-profit](https://rock.com/blog/for-more-than-profit) — `en`, 1,066 tokens, 4 env hits — keywords: `environment`×1, `environments`×1, `environmental`×1, `energy`×1
8. [https://rock.com/blog/integrity-innovation-detroit-rocket](https://rock.com/blog/integrity-innovation-detroit-rocket) — `en`, 1,517 tokens, 2 env hits — keywords: `energy`×2
9. [https://rock.com/blog/it-takes-a-village](https://rock.com/blog/it-takes-a-village) — `en`, 1,364 tokens, 2 env hits — keywords: `energy`×2
10. [https://rock.com/blog/national-volunteer-month](https://rock.com/blog/national-volunteer-month) — `en`, 909 tokens, 1 env hits — keywords: `energy`×1
11. [https://rock.com/blog/building-connections](https://rock.com/blog/building-connections) — `en`, 1,034 tokens, 2 env hits — keywords: `environmental`×1, `energy`×1
12. [https://rock.com/blog/reindustrialize-2-0-coming-to-detroit](https://rock.com/blog/reindustrialize-2-0-coming-to-detroit) — `en`, 684 tokens, 1 env hits — keywords: `energy`×1
13. [https://rock.com/blog/tigers-home-opener-2025](https://rock.com/blog/tigers-home-opener-2025) — `en`, 648 tokens, 2 env hits — keywords: `water`×1, `energy`×1
14. [https://rock.com/blog/how-hum-struck-a-chord-in-connectivity](https://rock.com/blog/how-hum-struck-a-chord-in-connectivity) — `en`, 1,273 tokens, 1 env hits — keywords: `energy`×1
15. [https://rock.com/blog/black-tech-saturdays](https://rock.com/blog/black-tech-saturdays) — `en`, 352 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 11
- `environment` × 2
- `environmental` × 2
- `rechargeable` × 1
- `solar` × 1
- `sustainability` × 1
- `environments` × 1
- `water` × 1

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
