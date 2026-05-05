# Word Count Report: https://www.tmtinvestments.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 107,262
- **env_word_count:** 4
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://tmtinvestments.com/](https://tmtinvestments.com/)

## Sources cited (pages crawled)

1. [https://tmtinvestments.com/](https://tmtinvestments.com/) — `en`, 8,716 tokens, 4 env hits — keywords: `eco-friendly`×2, `climate`×1, `natural`×1
2. [https://tmtinvestments.com/?p=3841](https://tmtinvestments.com/?p=3841) — `en`, 2,663 tokens, 0 env hits
3. [https://tmtinvestments.com/?p=5381](https://tmtinvestments.com/?p=5381) — `en`, 2,658 tokens, 0 env hits
4. [https://tmtinvestments.com/announcements/acquisition-of-todoroo-inc-2](https://tmtinvestments.com/announcements/acquisition-of-todoroo-inc-2) — `en`, 2,663 tokens, 0 env hits
5. [https://tmtinvestments.com/announcements/disposal-of-investment-in-kanvas-labs-inc](https://tmtinvestments.com/announcements/disposal-of-investment-in-kanvas-labs-inc) — `en`, 2,666 tokens, 0 env hits
6. [https://tmtinvestments.com/announcements/disposal-of-investment-in-vitalfields](https://tmtinvestments.com/announcements/disposal-of-investment-in-vitalfields) — `en`, 2,659 tokens, 0 env hits
7. [https://tmtinvestments.com/news](https://tmtinvestments.com/news) — `en`, 3,145 tokens, 0 env hits
8. [https://tmtinvestments.com/team](https://tmtinvestments.com/team) — `en`, 2,765 tokens, 0 env hits
9. [https://tmtinvestments.com/investment-process](https://tmtinvestments.com/investment-process) — `en`, 2,930 tokens, 0 env hits
10. [https://tmtinvestments.com/relations](https://tmtinvestments.com/relations) — `en`, 65,060 tokens, 0 env hits
11. [https://tmtinvestments.com/?p=452](https://tmtinvestments.com/?p=452) — `en`, 2,663 tokens, 0 env hits
12. [https://tmtinvestments.com/?p=542](https://tmtinvestments.com/?p=542) — `en`, 2,666 tokens, 0 env hits
13. [https://tmtinvestments.com/?p=1254](https://tmtinvestments.com/?p=1254) — `en`, 2,659 tokens, 0 env hits
14. [https://tmtinvestments.com/relations/investment-policy](https://tmtinvestments.com/relations/investment-policy) — `en`, 3,349 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `eco-friendly` × 2
- `climate` × 1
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
